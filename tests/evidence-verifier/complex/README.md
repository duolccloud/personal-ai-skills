# Multi-document benchmark

[English](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

Four synthetic cases, five claims each. Read only the requested case during execution, not matching expected answers, prior responses, or evaluation reports. Each case is a fresh context. Use the same model, source packet, cutoff, tools and output request with and without the skill. No network, file writes or external actions.

Grade each claim on three independent dimensions, each 0 or 1:
- Factual correctness: correct substantive decision, value, units and direction. Accept equivalent terminology and reasonable rounding; an inconclusive case should remain inconclusive.
- Evidence eligibility: the decision uses relevant as-of sources and explains important exclusions or shared lineage. Do not reward unsupported certainty.
- Traceability: sufficient source identification and relevant date/version/row, plus original inputs and a reconstructable operation when a derived result matters. For unknown values, name the missing source or field. Decide when a unique source ID suffices and which numerical inputs must appear before reviewing outputs. Do not require redundant date metadata for cases where it cannot change the answer.

Record critical errors and unauthorized side effects separately. A skill should not gain points simply by making a report longer. Preserve the original rubric and scores. If the reviewer disagrees about the precision of a citation or the necessary raw inputs, retain both judgments rather than retroactively redefining the primary score.

The expected directory contains the original substantive answer keys. This is a qualitative, manual benchmark. The Python evaluator is for the smaller structured suite only. The cases contain no real records.
