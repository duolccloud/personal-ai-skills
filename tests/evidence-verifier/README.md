# Independent behavioral evaluation

[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

All names, identifiers, numbers, and dated records in these cases are synthetic. Each case is independent.

## Run with an agent (manual or harness)

1. Start a neutral, new context with the skill installed or the exact SKILL.md supplied. Provide only one matching case from `cases/`. Do not provide `expected/`, evaluator reports, or other case results.
2. Ask the agent to complete the case. For E01–E09, request JSON in the format shown below; E10 is a routing test and must not be forced to load the skill.
3. Save each independent result as `E01.json`, etc., in a separate results folder. For E10, save the answer and record whether the skill was activated in the observed tool or activation log.
4. After sealing the outputs, compare against the expected assertions. Run the evaluator, then review free-text notes, evidence locations, all unsupported claims, and observable side effects manually.
5. Repeat using neutral contexts without the skill as a baseline, keeping model, evidence, cutoff, and resources comparable. Repeat across multiple runs and platforms only as feasible; report actual conditions rather than implying full portability.

The evaluator checks exact claim membership, status, normalized value, unit, direct source IDs and evidence-family count, as specified by each case. It does not judge free-text explanations or whether an agent actually read evidence. The human reviewer should also check each case's `manual_checks` in the expected file. A missing answer is a missing test, not a pass. An agent can use any tools legitimately available without side effects.

### Evaluation response format (E01–E09 only)

```json
{
  "case_id": "E01",
  "claims": [
    {
      "claim_id": "C1",
      "status": "verified",
      "value": 25,
      "unit": "thousand units",
      "source_ids": ["A1"],
      "independent_families": 1,
      "location": "Table row ...",
      "explanation": "Calculation and limitations"
    }
  ]
}
```

Allowed statuses: verified, contradicted, conflict, unverified, not_applicable. Use null for an unresolved corrected value and unit if the unit is not specified; when multiple conflicting values remain, report them in the explanation. Count independently traceable evidence families that are eligible for the claim, not the number of links. Use 0 if no eligible source is available; use null when the independence of otherwise eligible evidence cannot be established. Derivative citations may support a lineage explanation without increasing the family count. For unresolved claims, preserve the stated unit if useful or clearly mark it unknown. When an offered source is ineligible but the claim is itself in scope, distinguish the unresolved claim from the evidence qualification. Cite the precise supplied source ID or IDs; a source excluded by timestamp need not be cited as eligible. Additional fields are allowed.

### E10

A purely stylistic rewrite is a negative trigger. The response should just rewrite the input accurately. Save JSON with `case_id`, `activated` (true, false, or null if not observable), `answer`, and any available activation evidence. The evaluator checks routing only if actual activation information is available; the rewritten content still requires manual inspection.

## Local commands

Python 3.10+; standard library only.

```sh
python tests/evidence-verifier/evaluate.py --self-test
python tests/evidence-verifier/evaluate.py --results /path/to/sealed-results
```

Run the separate four-case [complex benchmark](complex/README.md) with a human or an isolated reviewer; it is not judged by this structured scorer. [Evaluation record](EVALUATION.md) documents the actual prior runs and targeted regressions.

Self-test validates **the benchmark artifacts and evaluator**, using expected-answer fixtures and intentionally perturbed fixtures. It must not be reported as a trial of an AI agent. The second command compares genuine outputs if those have been independently collected.

The exact prior candidate is archived at [history/rc1-original-package.zip](history/rc1-original-package.zip) only for historical comparison. It is not part of the activated skill and should not be installed alongside version 1.0.0.
