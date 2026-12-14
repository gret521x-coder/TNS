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

## Part B — Open questions (surfaced, not decided)
- OQ-01 (from V22 C-03): "Escalate to Safety, non-urgent" for check-out refusal. Open.
- OQ-02 (from V22 Section 2): the Section 2 tiers do not rank #10, #13, #14. Open.
- OQ-03 (from V22 C-09): count note. Open.
- OQ-04 (from V22): Module 6 and Conflict Register not yet appended to the V22 file. Open; V23 build supersedes but the gap is recorded.
- OQ-05: Safety "Transfer all cases as non-urgent" under the Dispatch step (non-urgent to Tier 1 or Tier 2) is ambiguous against the urgent rules for the same reasons. Open.

## Part C — Dispatch transfer mapping (playbook content, to be filled)
Not yet extracted: "All other cases with a ghosting reason that meets Safety transfer criteria", "All other cases (including Premium Support, Services, or Experiences)" under Dispatch. The raw HTML holds these. Pending.
