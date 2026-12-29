# v1.1.0-rc.3 targeted preview evaluation (2026-12-29)
[English](EVALUATION.md) | [繁體中文](EVALUATION.zh-TW.md) | [日本語](EVALUATION.ja.md)

**Status: pre-release candidate, not a complete release-quality pass.** Earlier v1.0.0 assessments are retained in the parent test directory. This candidate responds to user feedback about evidence location, what a source proves, and excessive detail. It is not a new fact-checking engine.

Tests used frozen synthetic sources and gold, separate execution and independent reviewers, and a manually supplied Skill. The natural file cases used the same simple one-line request. Within each run, the same agent handled several cases; these are not independent observations or statistical evidence.

| Targeted case | Result |
|---|---|
| Natural files, 5 cases / 44 claims | 44/44 decision status and value correct; 30/30 large-case rows independently recomputed and traceable. |
| Scope, H02 | As-of final amount unresolved; preliminary and post-cutoff values distinguished; shared source not double-counted. |
| H01 | Corrected number and source traceable. One alternative matching value (a different metric) shown in table but not explicitly excluded in prose. No unsolicited success-rate calculation. |
| Historical E04, E06 (3 claims) | 3/3 substantive status and values; original structured scorer 1/2 cases passed; full acceptance 0/2. E04 still omits the specific explanation of what an independent reviewer can establish. E06 C1 lists an ineligible direct source ID despite correctly ruling it out in prose. |
| Human usage | Two informal maintainer trials on the same synthetic beginner input; maintainer found the candidate more concise. Not an independent external usability study, time measurement or guarantee. |

Keep these caveats; a correct result can still have an incomplete evidence explanation or an incorrect structured field. The seven earlier targeted negative evidence fixtures were checked in rc.2, not a new full regression in rc.3. Installation/automatic activation, scanned PDFs, complex spreadsheet recalculation, external source access and cross-platform behavior remain incompletely tested. Use this preview with human review, especially for important decisions. No raw private user feedback or conversations are published. Examples use actual unedited synthetic trial outputs (translations separately labelled).
