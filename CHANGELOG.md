# Changelog

## 1.1.0-rc.3 (pre-release candidate)
 
- Prioritize discrepancies and present reported and checked values, their separate source locations and decisive evidence.
- Clearly distinguish what evidence supports from what it cannot establish, including possible causes, eligibility, scope and cutoff.
- Match detail to the task; avoid unnecessary repetition and unsolicited derived analysis while preserving claim-level traceability.
- Targeted evaluation covers real synthetic PDF/Excel/CSV files and historical regressions. Known structured-evidence and explanation gaps remain; see [preview evaluation](tests/evidence-verifier/rc3/EVALUATION.md). No claims of general human usability, accuracy improvement or platform compatibility.

## 1.0.0

- Kept the core workflow short and domain-independent.
- Explicitly retained original calculation inputs and operation in the final delivered audit, following observations of summary-stage loss during synthetic behavioral tests.
- Clarified evidence lineage, zero eligible observations versus unknown independence, and claim-level uncertainty versus ineligible supporting material.
- Refined the test evaluator's handling of legitimate equivalent terms; preserved original candidate scores separately.
- Added four synthetic multi-document cases, a manual benchmark rubric, and an evaluation report with limitations.
- Added fresh targeted regression checks for changed guidance. The documented results specify exactly which version was tested.

## 0.1.0-rc.1

- Initial portable skill, README, 10 synthetic cases and deterministic fixture evaluator.
- First-round single-case baseline comparison and second-round repeated multi-document comparison.
