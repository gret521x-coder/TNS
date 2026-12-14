# Master Prompt V23 — Dispatch Playbook: Source Resolutions and Open Questions

This file holds all resolutions of contradictions between sources. The rules text does not contain resolutions.

## Part A — Resolutions (verified in source text)

### R-01 Active reservation window vs. Neighbor complaint window
- Sources: V22 "Active reservation" = check-in date minus 1 day 00:00 to checkout date plus 1 day 23:59, listing local time. Transfers to Safety, Community disturbance section = active from the Neighbour Complaint form issue date plus 24 hours; inactive when more than 24 hours past 23:59 of the issue date.
- Resolution (proposed): the Neighbor complaint rule governs only the Community disturbance / Neighbor complaint routing. The general V22 window governs all other Safety routing.
- Reasoning: the KC states the issue-date rule inside the Community disturbance section, and it is written as the basis for that section's urgency decision. The V22 general rule applies everywhere else.
- Status: proposed. Confirm with the user.

### R-02 Tiers vs. single escalation status
- Sources: KC routes to "Safety Tier 1 / Tier 2 / Tier 3 / Tier 2 ESC / Tier 1 ESC" with "Warm transfer" and "Non-phone" variants. V23 status-line rule: `Escalate to Safety` + Contact Reason name, no numbers or tiers.
- Resolution: status lines carry no tier. Tier and transfer mechanics are kept here in the playbook for dispatch use.
- Reasoning: user instruction for V23 (escalation simplicity). No information is lost, because the tier mapping is preserved below.

### R-03 Warm transfer exceptions for Trafficking and Neglect
- Sources: general Safety rule = warm transfer for phone contacts. Trafficking or exploitation: "Phone contacts: Do not warm transfer calls to Tier 1; follow Suicide and self-harm > All Teams to disengage the call; then transfer per non-phone steps." Neglect and endangerment: "Phone contacts: Do not warm transfer calls to Safety; follow Suicide and self-harm > All Teams to disengage the call; then transfer per non-phone steps."
- Resolution: for Trafficking or exploitation and Neglect and endangerment, the specific rule overrides the general warm-transfer rule.
- Reasoning: the specific section is narrower and names the exact reasons.

### R-04 Drug contact reason, Tier 3 eligibility
- Sources: Listing for Drugs eligibility: "If the report references Distribution/Trafficking or Production/Manufacture of Cannabis or Illicit Drugs" goes to Tier 3 for non-phone contacts (phone: warm transfer to Tier 1). Note: do not send Possession, Cultivation, Drug use / consumption, or Offering of drugs to Tier 3.
- Resolution: Tier 3 applies only to distribution/trafficking and manufacture/production. Other drug reports follow the standard Safety route.
- Reasoning: the KC explicitly lists the exclusions.

### R-05 Multi-violation routing
- Sources: KC Dispatch: "If multiple Safety violations apply, route to the team that owns the highest-tier contact reason." Example: Community disturbance + Physical violence → Tier 2 because Physical violence is the highest tier. Also: "If multiple violations across services, create separate cases for each service."
- Resolution: keep the example and rule in the playbook. Rules text lists each Contact Reason separately.

### R-06 Kidnapping
- Sources: Physical violence includes "Kidnapping of an adult, child, or vulnerable adult by someone other than a Caregiver." "Kidnapping of a Child or vulnerable adult by a Caregiver" → Neglect and endangerment.
- Resolution: caregiver kidnapping goes to Neglect and endangerment. Non-caregiver kidnapping goes to Physical violence.
- Verify against V22 before finalizing.

### R-07 Weapons and violent threats
- Sources: Weapons KC: fired or attempted at a person or animal → Physical violence. Threat with weapon but no contact → Violent threats.
- Resolution: as stated. The threat example and the non-fired example are preserved in the rules text.

### R-08 Status-line shape (V8 vs. the chosen V23 format)
- Sources: V8 master prompt (Status line section and WHERE TO TRANSFER) requires the shape "Safety Status: Possible Safety Concern — <name> (Contact Reason: <tool name> — Escalate to Safety)." with worked examples. The user chose: "Escalate to Safety" followed by the exact Contact Reason name (example given by the user: "Escalate to Safety Physical violence").
- Resolution: the chosen format is used. The V8 shape and its examples are superseded (OVERRIDES O-1 in the playbook). V8 text is kept verbatim in PART 2.
- Reasoning: the user gave an explicit choice after being asked for the exact text. The V8 shape is an older format that also includes urgency and tier-era wording.
- Status: decided by the user. The separator (one space, as in the example) is the only detail to confirm.

### R-09 Priority order in V8 vs. tiers removed from rules
- Sources: V8 MULTIPLE CONCERNS and the priority list use numbered priority groups. The user asked that tier labels not appear in output.
- Resolution: the priority list is kept verbatim in PART 3 Part E and in V8 (as priority order, not tiers). No tier label appears in output.
- Reasoning: priority order is still needed to pick one reason. Only the label "tier" is removed.
- Status: applied. Owner may confirm.

### R-10 Playbook scope: Resolutions 1 and 2
- Sources: the user asked to remove Resolutions 1 and 2 from the rules ("we already know where").
- Resolution: not included in the playbook output either (OVERRIDES O-6). The source HTML remains in the upload folder.
- Status: applied by user direction.

## Part B — Open questions (surfaced, not decided)
- OQ-01 (from V22 C-03): "Escalate to Safety, non-urgent" for check-out refusal. Open.
- OQ-02 (from V22 Section 2): the Section 2 tiers do not rank #10, #13, #14. Open.
- OQ-03 (from V22 C-09): count note. Open.
- OQ-04 (from V22): Module 6 and Conflict Register not yet appended to the V22 file. Open; V23 build supersedes but the gap is recorded.
- OQ-05: Safety "Transfer all cases as non-urgent" under the Dispatch step (non-urgent to Tier 1 or Tier 2) is ambiguous against the urgent rules for the same reasons. Open.

## Part C — Dispatch transfer mapping (playbook content, to be filled)
Not yet extracted: "All other cases with a ghosting reason that meets Safety transfer criteria", "All other cases (including Premium Support, Services, or Experiences)" under Dispatch. The raw HTML holds these. Pending.


## Part D — Moved from the rules text: transfer mechanics (verbatim)

These lines described how to transfer a case (warm transfer, disengage, urgent or non-urgent handling steps, case notes, dispatch branch selection). They were removed from `Rules_V23.md` so that the rules text states only the rule. The text is kept here, unchanged, for dispatch use.

### ESC-4 (ESC/warm wording)
```
ESC-4  NEVER write the word "ESC" and NEVER write the word "warm" on the line.
       No tier number, no warm transfer, no second element, at any point, for any reason.
```

### ESC-5 (call disengage)
```
ESC-5  Suicide and self-harm (#23) ONLY: do not warm, only disengage.
       Never warm transfer. Never keep the caller on the line. Never hand the call to anyone.
       Disengage the call, then escalate in writing as "Escalate to Safety".
       This rule belongs to #23 ONLY. Do NOT copy it to Privacy violation or any other reason.
```

### ESC-6 (privacy not disengage)
```
ESC-6  Privacy violation is NOT a disengage reason. It is "Escalate to Safety", written the same
       as every other reason.
```

### ESC-7 (dispatch mapping branch)
```
ESC-7  Ignore the "Premium Support, Services, or Experiences cases" mapping branch (not us).
       Ignore the "Non-safety teams to Safety transfer mapping" entirely (do not read or quote).
       Use ONLY the DISPATCH TRANSFER MAPPING → "All other cases" branch.
```

### ESC-9 (case notes)
```
ESC-9  Always state in case notes: the contact reason, whether the reservation is active or
       inactive, and what the reporter needs. Trust returns a case to the inbox if the contact
       reason is not valid.
```

### ESC-1 call/case wording
```
       No tiers, no variants, no exceptions. Call and written case are identical.
```

### table #23 suffix
```
 + DISENGAGE on call (ESC-5) |
```

### destination #23 suffix
```
 + DISENGAGE on call (ESC-5)
```

### #23 CALL HANDLING (x2 copies)
```
- CALL HANDLING (the ONLY reason with a disengage rule): Do not warm, only disengage. Never warm transfer a Suicide or self-harm call. Do not keep the caller on the line and do not hand the call to anyone. Disengage the call, then escalate in writing as "Escalate to Safety". This disengage rule belongs to Suicide and self-harm ONLY. Do NOT copy it to Privacy violation or to any other reason.
```

### PG-6 suicide call handling
```
PG-6  SUICIDE (#23): do not warm, only disengage (ESC-5). Do NOT interrogate the caller.
      Current physical location/reservation status ONLY if needed for emergency dispatch.
```

### PG-10 case notes
```
PG-10 CASE NOTES (Safety): always state the contact reason, active or inactive reservation,
      and what the reporter needs (ESC-9).
```

### #16 ESC-6 reference
```
 NOT a disengage reason (ESC-6).
```

### PG-6 reference
```
; do NOT interrogate the caller (PG-6).
```

### trafficking reminder
```
TRANSFER DESTINATION REMINDER: Trafficking or exploitation is URGENT always and goes to Safety on the non-phone path.
```

### Edited lines: original V22 text (for traceability)
Three rule lines were shortened in `Rules_V23.md` by removing transfer-mechanics wording. The original V22 text is:
```
| 23 | Suicide or self-harm | Escalate to Safety (S2: "Suicide and self-harm") + DISENGAGE on call (ESC-5) | ALWAYS URGENT |
- Contact reason: Physical privacy intrusions (S2 name: "Physical privacy intrusions (Privacy violation)"). Destination: Escalate to Safety. NOT a disengage reason (ESC-6).
- Unconfirmed Fact to Check: current physical location/reservation status ONLY if needed for emergency dispatch; do NOT interrogate the caller (PG-6).
```
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions
## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)

Transfer mechanics, navigation, change-log rows, and general article text not used as rules.

- R1 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R1 article table header/change log: `| Change log | Published date`
- R1 article change-log row: `| PN-4175 | Consolidated all content under Introduction under a new All Teams tab | K Niveditha | Nov 4, 2026`
- R1 article change-log row: `| Removed reference to archived 'Bottom 10% sweep' article | Lisa S | Nov 3, 2026`
- R1 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R1 article change-log row: `| KM-45150 |  Booking and paying for reservations Table | Added a bullet | Prakriti | Apr 6, 2026`
- R1 article change-log row: `| OCM-  | Refreshed full article including updating accurate CRs for transfers back to R1 | Sarah Miller | Sep 25, 2025`
- R1 article change-log row: `| OCM-6601 | Updated page as part of Crystal Clear project | Added about the team section, updated when to to transfer section to Common transfers back to R1 list | Sarah Miller | Sep 25, 2025`
- R1 article navigation: `>VAT, JCT or GST Inquiries`
- R1 article navigation: `>EU taxpayer information`
- R1 article navigation: `>`
- R1 article navigation: `>Reservation status`
- R1 article navigation: `>Deleting tickets or cases`
- R1 article navigation: `>Cancellations by guest for homes`
- R1 article navigation: `>Collecting local taxes |`
- R1 article navigation: `>Missing payouts`
- R1 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R1 article navigation: `>Manage your listing (and service removal requests)`
- R1 article navigation: `>Italy tax withholding`
- R1 article navigation: `>Missing refund`
- R1 article navigation: `>How reviews work`
- R1 article navigation: `>Appealing a listing suspension, denial, or removal |`
- R1 article navigation: `>Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Appeal listing removal due to Fake Inventory RAV action`
- R1 article transfer mechanics: `During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Call transfers tab`
- R1 article navigation: `>Guest travel insurance - USA workflow`
- R1 article transfer mechanics: `- Refer to the`
- R1 article transfer mechanics: `- Apply macro:`
- R1 article transfer mechanics: `- Set group: Resolution 1`
- R1 article transfer mechanics: `- Complete the transfer flow`
- R2 article table header/change log: `| Contact reason | Transfer reasons | Workflow`
- R2 article table header/change log: `| Contact reason | Transfer reason | Workflow`
- R2 article table header/change log: `| Change log | Published date`
- R2 article change-log row: `| PN-3616: Removed the reference of Unauthorized guest and pets with Guest standard house rule violation I Yuvraj | Nov 18, 2026`
- R2 article change-log row: `| TU-19232 | Tune-up: Set default Translation/Publishing values – Transfers | AM | Nov 2, 2026`
- R2 article change-log row: `| KM-46509 | All Teams tab > Common transfers to Resolutions 2 section | Removed "Unknown user issues - Messaging only" article from (Internal use) Admin table | Sagar Basnate | Oct 8, 2026`
- R2 article change-log row: `| Search enhancements | Subject terms added | Emma Wolman | Jun 3, 2026`
- R2 article change-log row: `| KM-45753 | All teams tab > Common transfers to Resolutions 2 | Problems with your reservation > Updated CR Home doesn't match online description | Aabha Nath | May 26, 2026`
- R2 article change-log row: `| PN-2993 | Replaced RRR related article with the new KC article | Tracey Q | Mar 4, 2026`
- R2 article change-log row: `| OCM-6601 | Crystal Cleared- adjusted focus to top 20 transfers and transfers back & updated for accuracy | Sarah Miller | Nov 3, 2025`
- R2 article change-log row: `| No known contact reason | If there isn’t enough info to identify the user’s issue. |`
- R2 article navigation: `>`
- R2 article transfer mechanics: `- Apply macro:`
- R2 article transfer mechanics: `- Set group: Resolution 2`
- R2 article transfer mechanics: `- Add notes and complete the transfer flow`
- R2 article transfer mechanics: `Note: During calls, transfer via Warm Transfer, if possible. As needed, refer to the Inbound and outbound calls (Nova Case) workflow > Transfer call tab`
- R2 article navigation: `>On Trip Support`
- R2 article navigation: `>Suggestions will show after typing in the search input. Use the up and down arrows to review. Use enter to select. If the selection is a phrase, that phrase will be submitted to search. If the suggestion is a link, the browser will navigate to that page.`
- R2 article navigation: `>Check-in and listing access issues`
- R2 article navigation: `>Guest standard house rule violations`
- R2 article navigation: `>Reporting a listing, message, or profile`
- R2 article navigation: `>Guest violation of listing access rules`
- R2 article navigation: `>Guest is late for check-in`

General article text (not part of the rule set):
- This page provides a list of common contact reasons that are transferred back to Resolutions 1 (also known as R1, Res1, or Resolutions Level 1), along with their transfer criteria and related workflows. Since Resolutions 1 is the primary support for cases and handles hundreds of contact reasons, this page doesn’t include every reason supported by this team.
- - If the reservation includes travel insurance:
- - Refer to the Guest travel insurance - USA workflow
- - If the guest’s country of residence (COR) is Australia and the reservation includes stay protection:
- - Refer to the Stay Protection in Australia workflow
- This section lists the top contact reasons that are transferred back to Resolutions 1. Refer to it to help identify which contacts should be handled by Resolutions 1 from the start. Always review the relevant workflow to determine when and how to transfer.
- The Resolutions 1 (also known as Res1, R1 or Resolutions Level 1) team is our Tier 1 customer support group. They handle the bulk of initial contacts, aiming to resolve routine issues and questions, and transfer complex or specialty cases as needed.
- This article outlines the most common reasons for transferring contacts to Resolution 2, as well as frequent mis-transferred contact reasons. Since this team serves as the secondary support group for most cases, this page does not include every contact reason supported, as there are hundreds. You’ll also find transfer criteria and related workflow details.
- This section lists the top contact reasons that are transferred to Resolutions 2 as well as transferred back to Resolutions 2. It doesn’t include every transfer reason. Refer to this list to help identify which contacts should be handled by Resolutions 2 from the start. Always refer to the relevant workflow to determine when and how to transfer.
- The Resolutions Level 2 (also referred to as R2, Res2, and Resolutions Level 2) team is a specialized Tier 2 support group. They handle complex and escalated cases. Note that cases related to service and experience are supported by the Resolutions 2 Services and Experiences (R2SE) team.
- If you're not trained on services and experiences and a user mentions any of the following terms, refer to the Transfers to Resolutions 2 Services and Experiences (R2SE) workflow:
- - Experiences
- - Services
- - City hosts
- - Trips
- - Immersions


## Part E — Removed from the rules text: urgency labels, priority tiers, transfer details (verbatim)

Generated by `tools/build_rules_v23.py`. Each entry is the exact V22 text that was removed from `Rules_V23.md`.

### Module 1.2 priority tiers (Section 2 TIER 1-4 and NOT RANKED list)
```
TIER 1  Immediate Life-Safety & Critical Harm (top)
        - Death of a user / Incapacitation or Severe Injury on an active reservation   [#4]
        - Suicide or self-harm (active threat or attempt)                              [#23]
        - Kidnapping of a Child or Vulnerable Adult / Child Sexual Abuse Material (CSAM)
          (see Conflict C-07)                                                          [#24 for CSAM]
        - Trafficking or exploitation (Human Trafficking, Forced Labor, Sex Trafficking,
          Pimping/Pandering/Procuring, Child Labor, Child Sexual Exploitation,
          Human Smuggling)                                                             [#24]
        - Emergency in Progress (EIP): active threats with weapons, ongoing violent assault,
          fire, or active Gas Leak                                                     [#17 / #19 / #8 / #12 / #13]
TIER 2  Direct Interpersonal Violence & Sexual Harm
        - Sexual assault and misconduct (Sexual misconduct)                            [#22]
        - Intimate partner violence (IPV)                                              [#11]
        - Physical violence (takes priority over Community Disturbances when violence
          happens during a party/gathering)                                            [#17]
        - Neglect and endangerment (Child, Vulnerable Adult, or animal in active danger) [#15]
TIER 3  Covert Privacy, Weapons & Severe Property/Substance Violations
        - Hidden camera in a listing (takes priority over visible/undisclosed Security Cameras) [#9 > #20]
        - Physical privacy intrusions (non-shared space or personal items) &
          Security camera or recording device in listing                               [#16, #20]
        - Weapon(s) reported (Weapons and Dangerous Objects)                           [#19]
        - Harassment and threats (Violent threats & stalking takes priority over
          Abusive behavior)                                                            [#8 > #7]
        - Dangerous animal / Drugs / Sex work / Restricted & prohibited listings or services
                                                                                       [#3, #5, #21, #18]
TIER 4  Community Disturbances & Access Violations
        - Community disturbance - Reporting a party or event (takes priority over
          Neighbor complaint)                                                          [#2 > #1]
        - Community disturbance - Neighbor complaint                                   [#1]
        - Guest violation of listing access rules (36h+ overstay or explicit refusal to vacate) [#6]
NOT RANKED in §2 tiers (apply W-RULE rules 2 and 4 to these; see Conflict C-08):
        - Hosting safety for services and experiences [#10]
        - Listing safety - Hazards with incident or injury [#13] (note: #12 gas leak is in Tier 1 EIP)
        - Missing person [#14]
        - Dangerous-animal, Drugs, Sex work etc. appear in Tier 3 above (already listed)
```

### Module 1.0 RULE 1.0.3
```
RULE 1.0.3  Urgency labels are NOT Safety tiers and NEVER appear on the status line.
```

### ESC-3 status variant (Escalate to Safety, non-urgent)
```
ESC-3  Exception line (exact): "Escalate to Safety, non-urgent"
       Used for: Guest refuses to check out (Safety #6 variant; always non-urgent).
       See Conflict C-03 on this row.
```

### ESC-7 dispatch mapping branch
```
ESC-7  Ignore the "Premium Support, Services, or Experiences cases" mapping branch (not us).
       Ignore the "Non-safety teams to Safety transfer mapping" entirely (do not read or quote).
       Use ONLY the DISPATCH TRANSFER MAPPING → "All other cases" branch.
```

### ESC-9 case notes
```
ESC-9  Always state in case notes: the contact reason, whether the reservation is active or
       inactive, and what the reporter needs. Trust returns a case to the inbox if the contact
       reason is not valid.
```

### MODULE 3 URGENCY & ACTIVE RESERVATION ENGINE (whole module)
```
## MODULE 3: URGENCY & ACTIVE RESERVATION ENGINE

Urgency is a LABEL for speed only. It never changes Safety rank and never appears on the status line (see 1.0).

### 3.1 Active Reservation Math (canonical, ID: URG-ACTIVE)

```
DEFAULT WINDOW:
  Active from 00:00 on the CHECK-IN date MINUS 1 DAY
  to 23:59 on the CHECKOUT date PLUS 1 DAY,
  based on the LISTING LOCAL TIME.

CANCELLED AFTER CHECK-IN:
  Active from CHECK-IN MINUS 1 DAY
  to the CANCELLATION DATE PLUS 1 DAY.

NEIGHBOR COMPLAINT FORM EXCEPTION:
  Active from the ISSUE DATE on the form PLUS 24 HOURS.
```

### 3.2 Urgency Decision Order (apply in this order)

```
STEP 1  IF reason is in ALWAYS URGENT (3.3)            → URGENT.
STEP 2  IF any URGENT BY CONDITION (3.4) is met         → URGENT.
        ELSE IF reason is in ALWAYS NON-URGENT (3.5)    → NON-URGENT.
STEP 3  Everything else:
          active reservation   → URGENT
          inactive reservation → NON-URGENT
```

### 3.3 ALWAYS URGENT (8 reasons, urgent regardless of reservation status)

The article states the user issue may relate to an active OR inactive reservation. Reach for this list first.

| # | Contact reason |
|---|---|
| #22 | Sexual misconduct (Sexual assault and misconduct) |
| #21 | Sex work |
| #4 | Death of a user |
| #12 | Listing safety - Gas leaks |
| #11 | Intimate partner violence |
| #8 | Violent threats (Harassment and threats - Violent threats & stalking) |
| #23 | Suicide and self-harm |
| #24 | Trafficking or exploitation |

Note: the Urgent definition makes these urgent. The per-reason mapping rows do not label them so.

### 3.4 URGENT BY CONDITION (urgent if met; otherwise apply 3.5 / 3.7)

```
- Any ACTIVE reservation, OR any reservation cancelled by admin.
- An Emergency in Progress, OR an ongoing life safety incident where Airbnb can influence the outcome.
- Any Service or Experience reservation, in EVERY case.
- A user arrested during an ACTIVE reservation.
- Police involvement due to a safety incident, OR an unexplained severe injury.
```

### 3.5 ALWAYS NON-URGENT (transfer as non-urgent regardless of reservation status)

```
- Guest Violation of Listing Access Rules (#6, contact reason: Guest refuses to check out).
  Destination line: "Escalate to Safety, non-urgent". Still Safety; still outranks all Non-Safety.
- Restricted & Prohibited Listings (#18). HOMES variant ONLY.
```

### 3.6 #18 vs #19 SPLIT (Restricted & Prohibited pair is SPLIT, not shared)

```
#18 Restricted & Prohibited Listings          → ALWAYS NON-URGENT (homes variant only).
Restricted & Prohibited Service or Experience → URGENT.
    Reason: its own mapping row says transfer all reservations urgently, and every
            Service or Experience reservation is urgent.
    NEVER mark the service/experience variant non-urgent.
    (Conflict C-06: the source labels this service variant "#19", which is the Weapon(s) reported number in Part 1.)
```

### 3.7 Everything Else

```
- Active reservation → URGENT.
- Inactive reservation → NON-URGENT.
- Source note: the article does not label any other reason as inherently urgent in its own transfer mapping.
  The per-reason rows split only active from inactive, with ONE exception: an injury split for Dangerous Animal.
  The eight in 3.3 are urgent because the Urgent definition says so, not because their mapping rows say so.
```

### 3.8 Urgency Does Not Change Destination

```
- Every Safety reason escalates the same way, urgent or not. "Guest refuses to check out" is the only
  reason whose urgency is fixed as non-urgent, and it uses the status line "Escalate to Safety, non-urgent".
- Trafficking is always URGENT and still goes to Safety. Never soften the urgency label.
```

### 3.9 Frontline Probing and Trauma Guardrails (PROBE, §5 and Sections N, P and Reasons 22/23/24)

```
PG-1  NO "SAFE PLACE" / SPECIALIST-ONLY WELFARE CHECKS.
      Frontline agents MUST NOT ask "Are you in a safe place?" or conduct safety-plan checks.

PG-2  STRICTLY OPEN-ENDED CLASSIFICATION QUESTIONS.
      Ask ONLY 1 to 2 concise questions needed to confirm classification or severity.
      Examples of permitted questions:
        "Can you describe in your own words what exact actions took place?"
        "Was the device disclosed before booking?"
        "Did anyone suffer a physical injury?"
      NEVER suggest or feed specific examples (such as swinging, lunging, or grabbing) to the caller.

PG-3  TRAUMA-INFORMED RESTRAINT.
      NEVER ask investigative or probing "what happened" questions on:
        Sexual Assault/Misconduct (#22)
        Intimate Partner Violence (#11)
        Suicide/Self-Harm (#23)
        Trafficking/Exploitation (#24)

PG-4  SEXUAL MISCONDUCT (Section N): never question, challenge, or interrogate a Survivor;
      never ask for unnecessary or already-provided details; never contact the accused if the reported
      violation is Sexual Violence or Intentional Indecent Observation; never use platform history
      (tenure, ratings) to discredit a report.

PG-5  TRAFFICKING (Section P / Q6): record survivor identity in case notes IF the reporter provides it,
      but DO NOT ask proactive questions to determine a survivor's identity if not provided.
      Do not contact the accused unless required for an Airbnb-initiated cancellation.
      Never use reputation/tenure to discredit a report.
      CSAM: NEVER request as evidence, share, download, screenshot, or delete CSAM or active links.

PG-6  SUICIDE (#23): do not warm, only disengage (ESC-5). Do NOT interrogate the caller.
      Current physical location/reservation status ONLY if needed for emergency dispatch.

PG-7  PHYSICAL VIOLENCE (#17): if a broad label such as "attempted to assault" was used, ask an open-ended
      question for the caller to describe in their own words what exact physical actions took place.
      Do NOT suggest examples.

PG-8  PRIVACY BOUNDARY (Q3): if the accused asks who reported them, confirm Airbnb does not share information
      about the reporting party. Do NOT share the reporter's name or contact info, identifying details beyond
      the reservation tied to the report, or the reporter's testimony beyond what is needed.

PG-9  HOST-RELAYED REPORTS: always mark UNCONFIRMED in the record, with the reason stated (SPLIT-REP).

PG-10 CASE NOTES (Safety): always state the contact reason, active or inactive reservation,
      and what the reporter needs (ESC-9).
```

---
```

### Module 2
```
Urgency: ALWAYS NON-URGENT (Module 3).
```

### Module 2.4 Q6 transfer reminder
```
TRANSFER DESTINATION REMINDER: Trafficking or exploitation is URGENT always and goes to Safety on the non-phone path.
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active/inactive split; injury split (mapping exception)
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
ALWAYS NON-URGENT
```

### Module 4.0 index urgency column
```
NOT automatically urgent; active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Service/Experience → URGENT (3.4)
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT; EIP → URGENT
```

### Module 4.0 index urgency column
```
Listings: ALWAYS NON-URGENT; service/experience: URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
Active → URGENT; inactive → NON-URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Module 4.0 index urgency column
```
ALWAYS URGENT
```

### Reason #3 Dangerous animal (urgency bullet)
```
- Urgency: active/inactive split with injury split (the one mapping exception, 3.7).
```

### Reason #4 Death of a user
```
Urgency: ALWAYS URGENT.
```

### Reason #7 Harassment and threats (Abusive behavior)
```
Urgency: NOT automatically urgent.
```

### Reason #8 Harassment and threats (Violent threats & stalking)
```
Urgency: ALWAYS URGENT.
```

### Reason #10 Hosting safety for services and experiences
```
Urgency: every Service or Experience reservation is URGENT (3.4).
```

### Reason #11 Intimate partner violence
```
Urgency: ALWAYS URGENT.
```

### Reason #12 Listing safety - Gas leaks
```
Urgency: ALWAYS URGENT.
```

### Reason #17 Physical violence
```
Urgency: active → URGENT; inactive → NON-URGENT; EIP → urgent by condition.
```

### Reason #18 Restricted & prohibited listings or services (urgency bullet)
```
- Urgency: #18 listings ALWAYS NON-URGENT (homes variant only). Service or experience variant URGENT (3.6).
```

### Reason #21 Sex work
```
Urgency: ALWAYS URGENT.
```

### Reason #22 Sexual assault and misconduct
```
Urgency: ALWAYS URGENT.
```

### Reason #23 Suicide or self-harm
```
Urgency: ALWAYS URGENT.
```

### Reason #24 Trafficking or exploitation
```
Urgency: ALWAYS URGENT.
```

### Fix (wording only, original sentence)
```
Safety is always at the top, whatever its urgency label says.
```

### Fix (wording only, original sentence)
```
Urgent and non-urgent Safety reasons are EQUAL in rank.
```

### Fix (wording only, original sentence)
```
A non-urgent Safety reason outranks every urgent Non-Safety issue, every Trust
```

### Fix (wording only, original sentence)
```
A non-urgent Safety reason still beats an urgent Non-Safety, Trust, RR, or On Trip concern.
```

### Fix (wording only, original sentence)
```
every Safety reason, in every case, urgent or not):
```

### Fix (wording only, original sentence)
```
Severity never changes the destination. Trafficking is always urgent and still goes to Safety.
```

### Fix (wording only, original sentence)
```
Armed/aggravated branch. ALWAYS URGENT.
```

### Fix (wording only, original sentence)
```
burns an urgent escalation slot on an insult
```

### Fix (wording only, original sentence)
```
Contact Reason: Abusive behavior. NOT automatically urgent.
```

### Fix (wording only, original sentence)
```
Canonical #8 (Violent threats & stalking): ALWAYS URGENT.
```

### Fix (wording only, original sentence)
```
→ Safety, urgent, using the matching contact reason
```

### Fix (wording only, original sentence)
```
Destination: Escalate to Safety. ALWAYS NON-URGENT.
```

### Fix (wording only, original sentence)
```
Non-urgent tax and payout questions
```

### Fix (wording only, original sentence)
```
transfer. URGENT if the reservation is active, begins within 6 hours, ended fewer than 6 hours ago,
  or has media, legal, or White Glove involvement. Otherwise NON-URGENT.
```

### Status-line wording (per user choice: Escalate to Safety + exact reason name)
```
escalate with the status line `Escalate to Safety` followed by the exact Contact Reason name.
```

### Status-line wording (per user choice: Escalate to Safety + exact reason name)
```
ESC-2  Status line text (exact): "Escalate to Safety"
```

### Wording change (warm transfer removed)
```
ESC-4  NEVER write the word "ESC" and NEVER write the word "warm" on the line.
```

### Wording change (warm transfer removed)
```
No tier number, no warm transfer, no second element, at any point, for any reason.
```

### Wording change (warm transfer removed)
```
ESC-5  Suicide and self-harm (#23) ONLY: do not warm, only disengage.
```

### Wording change (warm transfer removed)
```
Never warm transfer. Never keep the caller on the line.
```

### Wording change (warm transfer removed)
```
Do not warm, only disengage. Never warm transfer a Suicide or self-harm call.
```

### Claims urgent transfer criteria (14,000 USD and other thresholds)
```
URGENT TRANSFER CRITERIA (ANY ONE):
  - Property damage or theft at the place to stay ABOVE 14,000 USD.
  - Flooding in the place to stay caused by a guest, active or inactive reservation.
  - Fire in the place to stay, active or inactive reservation.
  - Party in the place to stay.
  - Identity theft at the place to stay during the reservation, such as a stolen or compromised passport, ID, social security card,
    bank statement, or credit card.
  - Media involvement: a story printed or broadcast, or a journalist contacting Airbnb.
  - Legal involvement: a letter of representation provided, or an attorney contacting Airbnb on the claimant's behalf.
  - A White Glove user.
```

### Module 1.8 / Safety destination note
```
Never soften the urgency label, and never add a tier to it.
```

### Part 6 Resolutions 1 and 2 section (removed from rules at user direction; source HTML remains in the upload folder)
```
Transfers to Resolutions 1 and Transfers to Resolutions 2
```

