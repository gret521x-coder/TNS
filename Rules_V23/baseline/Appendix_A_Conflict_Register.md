## APPENDIX A: SOURCE CONFLICT REGISTER

These are internal contradictions or gaps in the V22 source. They are FLAGGED, not silently resolved. Where the source gives a default, that default is stated. The business owner should confirm each item before the rules are treated as final.

| ID | Location in source | Conflict or gap | Default applied in this architecture |
|---|---|---|---|
| C-01 | §2 #2 "Captures" and "Excludes"; §3 #12 Step 2 and "SHOOTING INSIDE A PARTY" | §2 #2 says a weapon discharged but not aimed "drops out of Safety entirely ... NOT #2". §3 #12 Step 2 and §2 #2 "SHOTS AT A PARTY" say the gathering of 2+ people is still #2, with the discharge described in the summary. | §3 #12 order of operations used as the operative rule (more specific): gathering stays #2; discharge is not a separate reason. Owner to confirm. |
| C-02 | §3 #12 | "No Safety Concern" is used as a written label for a non-aimed discharge, but that label is not defined anywhere else in the source. | Used verbatim where the source uses it. Owner to confirm it is a valid output label. |
| C-03 | §S2 table and §S3 table vs §S2 narrative and §7 | Guest refuses to check out: S2/S3 tables say "Escalate to Safety, non-urgent". The S2 narrative and §7 say its destination line is "Escalate to Safety, the same as every other reason". | Tables followed: "Escalate to Safety, non-urgent" (verbatim table value; also matches the user-required exact string list). |
| C-04 | §R1 vs §S8 | §R1: a host who needs to cancel goes to Resolutions "as I'm uncomfortable with this reservation". §S8: host cannot host → "I'm unable to host a reservation". | §S8 applied (more specific; explicitly says NOT to use "uncomfortable" for a physical defect). |
| C-05 | §7 and §ESC-8 vs §S4 and §S9.8 | Ghosting appeal: §7 says "goes to Safety Appeals". §S4 lists "Appealing an account suspension or removal" as a Trust contact reason; §S9.8 says appeals normally belong to Trust. | Safety-suspended ghosting appeals → Safety Appeals (§7). All other suspension appeals → Trust (§S4, §S9.8). Owner to confirm the boundary. |
| C-06 | §6 "CORRECTION" | The service-or-experience variant of Restricted & Prohibited is labelled "#19", but Part 1 #19 is Weapon(s) reported. The listing variant is #18. | Service variant treated as the Restricted & Prohibited Service or Experience destination (URGENT). Not mapped to #19. |
| C-07 | §2 Tier 1 vs §I and §Q5 | "Kidnapping of a Child or Vulnerable Adult" is Tier 1, but no reason is named for it. §Q5 lists kidnapping under Endangerment ("unless the accused is not a Caregiver"). | Caregiver kidnapping → #15. Non-Caregiver kidnapping has NO stated reason in source. Flagged; do not invent a reason. |
| C-08 | §2 hierarchy | #10, #13, and #14 are not named in the Section 2 tiers. | Ranked by W4 (more immediate consequence) and by Section 2B. Owner to confirm placement. |
| C-09 | §3 header | Header says "16 Critical Boundaries"; only items 1 to 13 are numbered. | No items 14 to 16 invented. Count note added (Module 2.1). |
| C-10 | (retired) | RETIRED after review. Not a conflict: the source is consistent (a neighbor complaint or party is Safety under W1). | None |
| C-11 | §S2 table: "Security camera or recording device NOT in a private space" | Row set is Safety-only; the disclosed-exterior-camera Permitted rule is Non-Safety. The table does not say "undisclosed". | Permitted vs Safety determined by §3 #8 and §L (disclosure gate). |
| C-12 | §S9.1 heading | Heading truncated in source: "...no matter what the original complaint w". | Preserved verbatim with truncation marker. |
| C-13 | §S1 "ESCALATION WORDING" | Source says "Escalate to Safety, then a closing parenthesis and a full stop", which is ambiguous punctuation. | Status string applied as "Escalate to Safety". Owner to confirm punctuation. |
| C-14 | §R1 | Parenthesis formatting break in the bed-bug exception ("-(Exception: ..."). | Content preserved as the bed-bug/pests exception (5.4). |
| C-15 | §S9.10 | Section present but empty. | Recorded as empty (6.10). |
| C-16 | Part 1 names vs §S2 names | Aliases: "Harassment and insults" vs "Harassment and threats (Abusive behavior)"; "Threatening behavior and stalking" vs "Harassment and threats (Violent threats & stalking)"; "Privacy violation" vs "Physical privacy intrusions"; "Domestic violence" vs "Intimate partner violence"; "Physical assault" vs "Physical violence"; "Other listing safety concern" vs "Listing safety - Hazards with incident or injury". | Part 1 name is canonical. §S2 alias shown in parentheses. Use the exact string the output system requires. |
| C-17 | §S2 "Drugs" rows | Two rows split by context (distribution vs possession). Both → Escalate to Safety. | No conflict in destination. Both rows kept. |
| C-18 | §Q2 Mold table vs §S8 | Mold outside listing safety → Resolutions under On Trip Support (Q2). Proactive hazard with no incident → Trust (S8). | Q2 applied for mold; S8 applied for other proactive hazards. Owner to confirm. |
| C-19 | §Q6 "Transfer destination reminder" | "goes to Safety on the non-phone path" implies a phone path exists, but §S1 says call and case are identical. | §S1 and ESC-1 applied (no phone-versus-case wording difference). |
| C-20 | §S1 Question 1 | Escalation wording says "never the word ESC and never the word warm", but §S1 also says for #23 "do not warm, only disengage". | Both kept. "Warm" is prohibited on the status line; disengage is call-handling for #23 only. |
| C-21 | §Section 8 bullet on missing keys | "→ Safety for discretionary loss review" is a destination word, not a reason. | Recorded as written. Owner to confirm the expected Safety line. |
| C-22 | (retired) | RETIRED after review. Not a conflict: the 72-hour AirCover window and the bed-bug exception are separate rules. | None |
| C-23 | (retired) | RETIRED after review. Not a conflict: overlapping regions route to RR either way (6.4 and 6.5). | None |
| C-24 | (retired) | RETIRED after review. Duplicate of C-18 (same uninjured-hazard destination question). | None |
| C-25 | §Section 3 #6 vs Part 2 Category 6 | Uninjured hazards: §3 #6 calls it "uninjured listing safety risk (non-incident)" with no reason number; Part 2 Category 6 calls it "Uninjured Listing Safety Hazards / Prohibited Content". | Part 2 Category 6 name applied. |
| C-26 | §Part 1 #6 "Captures" | "Guests accessing strictly prohibited/locked areas" is captured here "when not mapping to Physical privacy intrusions", but §Q3 treats locked personal items as Physical privacy. | Q3 applied first (Personal Items definition). |
| C-27 | §S4 Trust "Child exploitation imagery review" vs §2 Tier 1 and #24 CSAM | CSAM is a Safety reason (#24), but §S4 routes CSAM image review to Trust with "do not transfer the reporter's case". | Safety #24 applied when a Safety reason is present (W1). The Trust imagery-review route applies only when no Safety reason is present. Owner to confirm. |

---
