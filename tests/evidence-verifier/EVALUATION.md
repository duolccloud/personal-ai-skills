# Evaluation record

[English](EVALUATION.md) | [繁體中文](EVALUATION.zh-TW.md) | [日本語](EVALUATION.ja.md)

This document reports observed synthetic trials and their limits. It is not a claim of statistical significance, automatic platform support, or guaranteed factual accuracy.

## 0.1.0-rc.1: first behavioral comparison

20 new single-task contexts: 9 fact-audit case pairs and one negative-routing pair. One independent reviewer checked representative ambiguous results. The original schema-exact score was **7/9 with the skill, 6/9 without**. Both groups reached correct substantive conclusions on all nine audit cases. The routing example was a manual discovery simulation, not platform telemetry.

Most exact-score discrepancies concerned equivalent units, eligible-source count versus unknown provenance, derivative-source citations, and unverified versus ineligible terminology. The original scores remain frozen. The 1.0.0 structured evaluator accepts clearly defined equivalent fields, with separate manual checks; this change is prospective and does not rewrite the old score. An exact archived candidate package is included in history/ for historical comparison; do not use the 1.0.0 scorer to reconstruct the prior exact scores. The originally recorded score vectors are preserved as historical observations.

## 0.1.0-rc.1: multi-document benchmark

Four cases × five claims × three independent replications × two conditions = **24 contexts, 120 claim assessments**. All execution responses completed; the instructed skill group reported actually reading the same 44-line candidate. The baseline was not given the skill. Four non-execution reviewers examined anonymized summaries of the final responses. Both groups correctly determined **60/60** factual claims and used eligible evidence on **60/60**. No critical numerical or scope error was found in the supplied final responses.

The reviewers' exploratory trace-detail scores were 45/60 with the skill and 34/60 without. This is a descriptive tally based on condensed review copies; reviewers applied differing strictness across cases, so it should not be treated as a robust estimate of effect. The strongest useful observation was that summary-stage compression lost original calculation inputs even when the answer itself was right. In the sensor example, all three candidate-skill final outputs omitted the full conversion calculation, while one of three baseline outputs retained it.

Thus the skill was **not demonstrated to improve factual accuracy** relative to this well-performing baseline. It is offered as a reusable process specification, especially for preserving source eligibility and traceability, not as a claim of superior intelligence.

## 1.0.0: targeted regression

Five new contexts using the revised public-release manuscript: three independent replays of X03, one combined lineage/eligibility/missing-data case, and one simulated negative trigger. These are targeted checks on the changed guidance, not a complete rerun of the earlier comparison.

All three sensor replays retained the original corrected Fahrenheit measurement, conversion formula, Celsius result and uncertainty calculation in their final replies, with all 15 claim conclusions substantively correct. The combined lineage and eligibility test correctly separated one underlying measurement from duplicate publications, zero eligible final evidence from an unknown final value, and an unverified December claim from the ineligible November source (3/3). The routing simulation did not load the skill for a rewriting-only task. Final outputs are archived in `results/v1-targeted-regression.jsonl`. The main change is a small addition requiring preservation of decisive calculation inputs and output, not new domain-specific policy.

## Scope and limitations

All evidence was synthetic and supplied directly to agents. Skill trials and controls used the same source packets and comparable tasks within each pair; wording was transcribed from the case definitions, not an automated harness. No external retrieval was tested. Tests ran in a single agent environment with fresh task contexts, not across separate model families or independent platforms. Exact per-run model versions, seeds, tokens, or total compute usage were unavailable; do not infer such data from output length. Skill-read confirmations were self-reported by the agents, not independent activation telemetry. Only the tested candidate and targeted final regressions are claimed, not exhaustive 1.0.0 behavior or improvements for arbitrary real-world tasks.

The deterministic evaluator's self-test checks known-answer fixtures and intentionally invalid variants. It is not a behavioral result. Real deployments should test their own source formats, traceability, permission boundaries, and independent reviewers.

**Publication status note (2026-12-26):** The original report ended with the statement that the pre-publication package did not imply a redistribution license or public release. The repository subsequently released [v1.0.0](https://github.com/duolccloud/personal-ai-skills/releases/tag/v1.0.0) under the [MIT License](../../LICENSE). This note updates publication status only; it does not alter the test results or judgments.
