# Evidence Verifier

A portable Agent Skill for checking factual claims and calculations against traceable evidence. It is useful for reports, research notes, spreadsheets, articles, and operational data without requiring a particular subject domain or storage platform.

**Version:** 1.0.0, complete publication-review package. Distribution license and actual publication remain pending the owner’s decision.

## What it does

- Checks that the source actually supports the claim using the right measure, unit, period, publication time, and version.
- Recomputes consequential arithmetic and distinguishes original observations from calculations, estimates, and interpretations.
- Detects duplicate evidence families, stale revisions, unresolved conflicts, and source gaps.
- Reports corrections and uncertainty without silently changing records.

## Use

If your agent supports the [Agent Skills open standard](https://agentskills.io/specification), install or import the entire `skills/evidence-verifier/` directory using that agent's documented mechanism. Alternatively, supply the `SKILL.md` document and relevant evidence to an assistant for a one-off audit. The skill has no required connector, external script, paid service, network access, or multi-agent environment. Access to external evidence depends on the host and the user's permissions.

Example request:

> Check the figures in my report against these source tables. Use only information available at the stated cutoff. Show any discrepancies, exact source locations, calculations, and claims that cannot be checked.

Results can be formatted for the reader. The skill does not execute transactions, modify the source, make decisions on behalf of the user, or publish anything automatically.

## Test suite

The repository includes ten isolated synthetic checks, four multi-document benchmark cases, separate expected assertions, and a local Python evaluator. They are outside the skill directory so they are not loaded at run time. Read [test instructions](tests/evidence-verifier/README.md) and [evaluation report](tests/evidence-verifier/EVALUATION.md). The local checks validate benchmark artifacts and scoring logic; independently executed agent responses require separate evaluation. The evaluation distinguishes tested revisions, actual behavior, and untested platforms.

## 採用方式（繁體中文）

這是一項通用的 AI 查核技能：核對數字、資料期間、公布時間、版本、單位及原始證據，主動標出矛盾、未核實資料與不適格證據，但不擅自改寫正式資料。使用時將技能與待查核主張、合法可讀的原始資料交給 AI 即可，不限定金融或特定工具。輸出可使用你指定的語言。

## License and status

A redistribution license has not been selected yet; the package is ready for owner review before publication. Do not assume reuse or redistribution rights until the owner chooses and adds a license. The synthetic test materials are not historical records or third-party data. No private source files, internal project references, credentials, or proprietary trading rules are included.
