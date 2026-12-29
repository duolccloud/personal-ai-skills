# Evidence Verifier

[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

A reusable Agent Skill for checking factual claims and calculations against traceable evidence. It works with reports, research notes, spreadsheets, articles, and operational data without requiring a particular industry or storage platform.

**Version:** 1.1.0-rc.3 (pre-release) · **License:** [MIT](LICENSE)

## Try the preview with real files
 
This pre-release is not the stable version. [v1.0.0 remains the official release](https://github.com/duolccloud/personal-ai-skills/releases/tag/v1.0.0).

- Download the [beginner report](tests/evidence-verifier/rc3/examples/beginner/input/report.md), [Excel source](tests/evidence-verifier/rc3/examples/beginner/input/dispatch_final.xlsx) and [SKILL.md](skills/evidence-verifier/SKILL.md). Attach them to a new AI chat, then simply ask: **Please check whether the numbers in this report match the original source data.**
- See the [actual trial output](tests/evidence-verifier/rc3/examples/beginner/sample-output.md) (Traditional Chinese), [English explanation](tests/evidence-verifier/rc3/examples/beginner/sample-output.en.md) (translation, not a separate trial), and [more examples](tests/evidence-verifier/rc3/README.md). Do not supply sample outputs when testing.
- The preview prioritizes discrepancies, shows the report and checked values with their respective sources, and identifies material limits on what the evidence proves. It adapts detail to the task, without an extra operating mode.
- [Preview validation and known limitations](tests/evidence-verifier/rc3/EVALUATION.md). Please report real usage feedback via [Issues](https://github.com/duolccloud/personal-ai-skills/issues); avoid sharing confidential data.

## Quick start

### 1. Get the skill

Open [SKILL.md](skills/evidence-verifier/SKILL.md) and use GitHub's download button to save it. Attach the file to an AI conversation that accepts files, together with the report and its source data. No installation is needed for a one-off audit.

### 2. Try a simple example

The following data is fictional. Assume the two figures use the same accounting basis and refer to consecutive months in the same year.

| Month | Revenue (TWD) |
|---|---:|
| February | 10,000,000 |
| March | 12,000,000 |

**Report claim:** March revenue increased by 30% from February.

Copy the table and claim into your conversation with the skill attached, then ask:

> Please check whether the numbers in this report match the original source data.

### 3. Expected result

- Status: Contradicted
- Reported growth: 30%
- Correct growth: 20%
- Calculation: (12,000,000 − 10,000,000) / 10,000,000 × 100% = 20%
- Evidence: February and March rows of the source table.

This example demonstrates the expected audit format, not a guarantee of accuracy for every task.

## What it does

- Checks whether evidence supports the claim using the correct measure, unit, period, publication time, and version.
- Recomputes consequential arithmetic and separates observations from calculations, estimates, and interpretations.
- Identifies duplicate evidence families, stale revisions, unresolved conflicts, and missing evidence.
- Reports corrections and uncertainty without silently changing official records.

## Repeated use

If your AI agent supports the [Agent Skills open standard](https://agentskills.io/specification), install or import the entire [skills/evidence-verifier/](skills/evidence-verifier/) directory using that platform's documented mechanism. Otherwise, provide SKILL.md and the relevant evidence for each audit.

The skill itself requires no particular connector, external script, paid service, network access, or multi-agent environment. Access to external evidence depends on the host and your permissions. It does not execute transactions, modify sources, make decisions for you, send reports, or publish content automatically.

## Testing and limitations

The repository contains ten isolated synthetic cases, four multi-document benchmark cases, expected assertions, and a local Python evaluator. These test artifacts are separate from the skill directory and are not loaded during ordinary use.

See [test instructions](tests/evidence-verifier/README.md) and [evaluation report](tests/evidence-verifier/EVALUATION.md). The evaluation includes 49 agent trials across the candidate and final versions; it distinguishes actual behavior, evaluator checks, and untested platforms. Cross-platform installation and live external evidence retrieval have not been independently validated. The experiments do not establish universal improvements in accuracy.

## License

Released under the [MIT License](LICENSE). The test materials are synthetic. No private source files, internal project references, credentials, or proprietary trading rules are included.

[Official release v1.0.0](https://github.com/duolccloud/personal-ai-skills/releases/tag/v1.0.0)
