# Rules V23 — Dispatch Rules Set (INDEX)

Status: IN PROGRESS. Built as a multi-file set. Each file is appended in chunks.

## Files
| File | Contents | Status |
|---|---|---|
| 00_INDEX.md | This index and build status | Current |
| Master_Prompt_V23_Resolutions.md | Playbook: source conflicts, resolutions, reasoning, open questions | Started |
| Module_1 ... Module_6 | Rules text (V22 six-module architecture, plus KC articles) | Not started |

## Rules for this set
- Rules text states rules only. It does not state resolutions, reasoning, or dispatch steps.
- Resolutions and dispatch playbook content live in Master_Prompt_V23_Resolutions.md.
- Escalation status line format: `Escalate to Safety` followed by the exact Contact Reason name. No numbers, no tiers.
- Preserve verbatim: Contact Reason strings, numeric thresholds, geographic exceptions, edge-case examples.
- Single-source anchoring: each duplicated rule has one canonical block referenced by ID.

## Source inventory (13 KC articles + V22)
Sources: `/tmp/kc/u_*.txt` (de-duplicated extraction of the uploaded HTML); `Rules V22 XML.txt`; `Rules_V22_Decision_Tree_Architecture.md`; `Master_Prompt_V8_Patched.txt`.

| # | KC article | Extracted size (bytes) | Processed |
|---|---|---|---|
| 1 | Listing safety | 116,917 | No |
| 2 | Neglect and endangerment | 68,662 | No |
| 3 | On Trip Support | 94,337 | No |
| 4 | Physical privacy intrusions | 100,252 | No |
| 5 | Physical violence | 77,908 | No |
| 6 | Trafficking or exploitation | 84,115 | No |
| 7 | Transfers to Claims | 34,715 | No |
| 8 | Transfers to Regulatory Response | 62,313 | No |
| 9 | Transfers to Resolutions 1 | 8,187 | No |
| 10 | Transfers to Resolutions 2 | 6,379 | No |
| 11 | Transfers to Safety | 42,157 | Partial (transfer table, Safety section scanned to Physical violence, Sexual assault, Intimate partner, Harassment, Death, Trafficking, Physical privacy, Neglect, Dispatch, Warm transfer) |
| 12 | Transfers to Trust | 43,984 | No |
| 13 | Weapons and Dangerous Objects | 44,007 | No |

"Processed" means the content has been read in full and its rules written into the module files. Nothing is processed yet beyond the partial Safety scan.

## Baseline (added this turn)
`Rules_V23/baseline/` holds the V22 output split by module, copied verbatim (whitespace-equal to `Rules_V22_Decision_Tree_Architecture.md`). This is the starting point for V23. KC content, V23 parsing changes and resolutions are added on top, not retyped. Not yet modified. Module 6 and Appendix A are already present in V22, so the earlier "missing Module 6" note is superseded.

## Format change (this turn)
The user asked for ONE file, organized by contact reason (definitions, general information, where to transfer). `Rules_V23/Rules_V23.md` is that file. It is built from the V22 baseline by script, and every non-empty V22 line is present in it (verified).
- Part 2 (Safety #1–#24): each reason has "Where to transfer" (exact contact reason, status line, V22 destination, urgency) and "Definitions and general information" (V22 Module 4 fields, verbatim).
- Part 1 (engine), Part 3 (shared Safety definitions), Parts 4–5 (Non-Safety/On-Trip, RR), Part 6 (appendices) are verbatim from V22. They still need reorganizing per contact reason.
- KC articles are not merged yet. The 13 KC articles are the next step.
- Old `baseline/` and the multi-file plan are superseded; `Master_Prompt_V23_Resolutions.md` stays separate, as the playbook.

## Jump index and transfer-mechanics removal (this turn)
- `Rules_V23.md` now opens with a glossary, "Why the user is contacting Airbnb", that links each Safety contact reason to its section (`#S01`–`#S24` anchors).
- Transfer-mechanics wording (warm transfer, disengage on call, transfer-path and case-note steps, dispatch branch selection) was removed from the rules text and moved verbatim to `Master_Prompt_V23_Resolutions.md`, Part D. The urgency labels (URGENT / NON-URGENT) stay, because they are classification rules.
- Appendices A and B (V22 conflict register and coverage map) still contain the original wording. They are records, not rules, and were left unchanged.
