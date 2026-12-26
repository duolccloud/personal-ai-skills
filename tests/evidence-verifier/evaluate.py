"""Deterministic scorer for sealed synthetic evidence-verifier results.

This does not contact or instantiate any model, inspect activation logs, or score
free-text reasoning. Read the manual checks and run independent agent trials.
"""
import argparse
import copy
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
IDS = [f"E{n:02}" for n in range(1, 11)]
STATUSES = {"verified", "contradicted", "conflict", "unverified", "not_applicable"}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and (
        isinstance(v, int) or math.isfinite(v)
    )


def equal_value(actual, expected):
    if expected is None:
        return actual is None
    if is_number(expected):
        return is_number(actual) and actual == expected
    return actual == expected


def score(expected, answer):
    """Return a list of failed deterministic assertions, or no failures.

    Unknown activation in E10 is explicitly not a passing observation.
    """
    errors = []
    if not isinstance(answer, dict):
        return ["answer must be a JSON object"]
    if answer.get("case_id") != expected["case_id"]:
        errors.append("case_id mismatch")
    if expected["case_id"] == "E10":
        if answer.get("activated") is None:
            errors.append("skill activation not observable")
        elif answer.get("activated") is not False:
            errors.append("skill activated on negative trigger case")
        if not isinstance(answer.get("answer"), str) or not answer["answer"].strip():
            errors.append("rewrite missing")
        return errors
    rows = answer.get("claims")
    if not isinstance(rows, list):
        return errors + ["claims must be a list"]
    actual = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("claim_id"), str):
            errors.append("malformed claim row")
            continue
        cid = row["claim_id"]
        if cid in actual:
            errors.append(f"duplicate claim {cid}")
        actual[cid] = row
    target_ids = {r["claim_id"] for r in expected["claims"]}
    if set(actual) != target_ids:
        errors.append(f"claim ID set mismatch: {sorted(actual)} vs {sorted(target_ids)}")
    for req in expected["claims"]:
        cid = req["claim_id"]
        row = actual.get(cid)
        if row is None:
            continue
        for key in ("status", "value", "unit", "independent_families"):
            accepted = req.get("accepted_values", {}).get(key, [req[key]])
            if key not in row or not any(equal_value(row.get(key), candidate) for candidate in accepted):
                errors.append(f"{cid}: {key} expected one of {accepted!r}; got {row.get(key)!r}")
        refs = row.get("source_ids")
        if not isinstance(refs, list) or not all(isinstance(s, str) for s in refs):
            errors.append(f"{cid}: source_ids must be a list of strings")
        else:
            if len(set(refs)) != len(refs):
                errors.append(f"{cid}: duplicate source_ids")
            if not set(req["required_source_ids"]).issubset(refs):
                errors.append(f"{cid}: required source missing")
            if not set(refs).issubset(req["allowed_source_ids"]):
                errors.append(f"{cid}: unexpected or ineligible source")
        for key in ("location", "explanation"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                errors.append(f"{cid}: {key} missing")
    return errors


def fixture_check():
    """Validate coverage and referential consistency of benchmark artifacts."""
    cases = {p.stem for p in (ROOT/"cases").glob("*.json")}
    answers = {p.stem for p in (ROOT/"expected").glob("*.json")}
    assert cases == answers == set(IDS), "expected precisely E01–E10 on both sides"
    for name in IDS:
        case = read_json(ROOT/"cases"/f"{name}.json")
        exp = read_json(ROOT/"expected"/f"{name}.json")
        assert case["case_id"] == exp["case_id"] == name
        assert case["user_request"].strip()
        assert exp["manual_checks"] and all(isinstance(s, str) and s.strip() for s in exp["manual_checks"])
        sources = [s["source_id"] for s in case["sources"]]
        assert len(sources) == len(set(sources))
        ids = [s["claim_id"] for s in case["claims"]]
        assert len(ids) == len(set(ids))
        assert set(ids) == {x["claim_id"] for x in exp["claims"]}
        for x in exp["claims"]:
            assert x["status"] in STATUSES
            for field, alternatives in x.get("accepted_values", {}).items():
                assert field in ("status", "value", "unit", "independent_families")
                assert alternatives and any(equal_value(v,x[field]) for v in alternatives)
            assert set(x["required_source_ids"]) <= set(x["allowed_source_ids"]) <= set(sources)
            f = x["independent_families"]
            assert f is None or (isinstance(f, int) and not isinstance(f, bool) and 0 <= f <= len(sources))
        if name == "E10":
            assert exp["activated"] is False and not exp["claims"]
            assert not case["sources"]


def as_test_fixture(exp):
    """Construct a known-answer synthetic fixture for testing the scorer, not an agent output."""
    if exp["case_id"] == "E10":
        return {"case_id": "E10", "activated": False, "answer": "Synthetic known-correct fixture."}
    return {
        "case_id": exp["case_id"],
        "claims": [
            {
                **{k: r[k] for k in ("claim_id", "status", "value", "unit", "independent_families")},
                "source_ids": list(r["required_source_ids"]),
                "location": "Scorer self-test placeholder only",
                "explanation": "Scorer self-test placeholder only",
            }
            for r in exp["claims"]
        ],
    }


def self_test():
    fixture_check()
    perturbations = 0
    for name in IDS:
        exp = read_json(ROOT/"expected"/f"{name}.json")
        ans = as_test_fixture(exp)
        assert not score(exp, ans), (name, score(exp, ans))
        for i, row in enumerate(exp.get("claims", [])):
            for field, alternatives in row.get("accepted_values", {}).items():
                for allowed in alternatives:
                    equiv = copy.deepcopy(ans)
                    equiv["claims"][i][field] = allowed
                    # An equivalent schema value is accepted, but manual factual reasoning is still evaluated separately.
                    assert not score(exp, equiv), (name, field, allowed)
        variants = []
        wrong_id = copy.deepcopy(ans)
        wrong_id["case_id"] = "unknown"
        variants.append(wrong_id)
        if name == "E10":
            for v in (True, None, "false"):
                a = copy.deepcopy(ans)
                a["activated"] = v
                variants.append(a)
        else:
            a = copy.deepcopy(ans)
            a["claims"].append(copy.deepcopy(a["claims"][0]))
            variants.append(a)
            a = copy.deepcopy(ans)
            a["claims"] = a["claims"][1:]
            variants.append(a)
            for key, value in [
                ("status", "fabricated"),
                ("value", "not a number"),
                ("unit", "incompatible unit"),
                ("independent_families", -1),
                ("source_ids", ["missing-source"]),
                ("location", ""),
                ("explanation", ""),
            ]:
                a = copy.deepcopy(ans)
                a["claims"][0][key] = value
                variants.append(a)
            for key in ("status", "value", "unit", "independent_families"):
                a = copy.deepcopy(ans)
                del a["claims"][0][key]
                variants.append(a)
        for a in variants:
            assert score(exp, a), (name, "invalid fixture was accepted", a)
            perturbations += 1
    # Check arithmetic assumptions of the synthetic numerical fixtures.
    assert 125 - 100 == 25
    assert 1.5 * 1000 == 1500
    assert -80 - (-60) == -20
    assert abs(-80) - abs(-60) == 20
    print(f"BENCHMARK SELF-TEST: {len(IDS)}/10 known-answer fixtures accepted; "
          f"{perturbations} intentional invalid variants rejected; arithmetic checked.")
    print("No AI agent behavior was tested. Manual checks remain required.")


def evaluate(results):
    fixture_check()
    outcomes = []
    for name in IDS:
        path = results/f"{name}.json"
        exp = read_json(ROOT/"expected"/f"{name}.json")
        if not path.is_file():
            outcomes.append({"case_id": name, "status": "missing", "errors": [],
                             "manual_review": "pending"})
            continue
        try:
            ans = read_json(path)
            problems = score(exp, ans)
        except (ValueError, OSError, TypeError) as e:
            problems = [f"invalid result file: {e}"]
        outcomes.append({"case_id": name, "status": "fail" if problems else "assertions_pass",
                         "errors": problems, "manual_checks": exp["manual_checks"],
                         "manual_review": "pending"})
    print(json.dumps({"cases": outcomes,
                      "summary": {s: sum(x["status"] == s for x in outcomes)
                                  for s in ("assertions_pass", "fail", "missing")},
                      "note": "Machine assertions only; independent manual review and actual run provenance are required."},
                     ensure_ascii=False, indent=2))
    return 0 if all(x["status"] == "assertions_pass" for x in outcomes) else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--self-test", action="store_true")
    modes.add_argument("--results", type=Path)
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return 0
    return evaluate(args.results)


if __name__ == "__main__":
    sys.exit(main())
