## MODULE 1: EXECUTION PIPELINE & HARD OVERRIDES (Gate 0 → Gate 4)

### 1.0 Global Order and Hard Rules

```
RULE 1.0.1  Evaluate every call, live caption, or written message in this exact order:
            G0 → G1 → G2 → G3 → G4. Stop at the first gate that produces a genuine match,
            EXCEPT that G1 always outranks G2 and G3 (see W-RULE).
RULE 1.0.2  Safety is always at the top, whatever its urgency label says.
            Urgent and non-urgent Safety reasons are EQUAL in rank.
            A non-urgent Safety reason outranks every urgent Non-Safety issue, every Trust
            reason, every Regulatory Response trigger, and every On Trip issue.
            Urgency decides how fast a case moves. It never decides whether Safety comes first,
            and it can never push a Safety reason below a Non-Safety one.
RULE 1.0.3  Urgency labels are NOT Safety tiers and NEVER appear on the status line.
RULE 1.0.4  There is no tier number on any Safety reason. Severity affects urgency, never destination.
```

### 1.1 Gate 0: Universal Exclusion (Safety Ghosting)

```
IF   caller/user has already had their account suspended or removed by Safety
AND  is reaching out to appeal, inquire about status, or dispute a Safety decision
     (or ask why they were suspended, appeal the removal, or request reactivation)
THEN classify as Non-Safety: Appeal account suspension.
     DO NOT classify under Part 1 Safety Contact Reasons.
     Destination: Safety Appeals per §7 (see Conflict C-05; S9.8 and Module 6.8 for RR pushback).
ELSE continue to G1.
```

### 1.2 Gate 1: Safety Evaluation (All 24 Reasons)

Rule: Never classify as Non-Safety if a Part 1 Safety definition is met or strongly suspected.
Full definitions: Module 4. Priority ordering among Safety reasons: Section 2 Tiers (below).

```
IF   any Part 1 Safety definition is met OR strongly suspected
THEN write a Safety reason (Module 4). Go to ESC-LINE.
     Gate 2 and Gate 3 are still evaluated for LOSING concerns (see W-RULE).
ELSE continue to G2.
```

Safety Index (IDs and exact Contact Reason names, verbatim from Part 1):

| ID | Exact Part 1 name |
|---|---|
| 1 | Community disturbance - Neighbor complaint |
| 2 | Community disturbance - Reporting a party or event |
| 3 | Dangerous animal |
| 4 | Death of a user |
| 5 | Drugs |
| 6 | Guest violation of listing access rules |
| 7 | Harassment and threats (Abusive behavior) |
| 8 | Harassment and threats (Violent threats & stalking) |
| 9 | Hidden camera in a listing |
| 10 | Hosting safety for services and experiences |
| 11 | Intimate partner violence |
| 12 | Listing safety - Gas leaks |
| 13 | Listing safety - Hazards with incident or injury |
| 14 | Missing person |
| 15 | Neglect and endangerment |
| 16 | Physical privacy intrusions |
| 17 | Physical violence |
| 18 | Restricted & prohibited listings or services |
| 19 | Weapon(s) reported |
| 20 | Security camera or recording device in listing |
| 21 | Sex work |
| 22 | Sexual assault and misconduct |
| 23 | Suicide or self-harm |
| 24 | Trafficking or exploitation |

Section 2 Priority Hierarchy (orders Safety reasons against each other ONLY):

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

### 1.3 Gate 2: Regulatory Response (RR) Fast Triggers

Applies only when Gate 1 produced no Safety reason. Full detail: Module 6.

```
IF   any S9.1 fast trigger is present (Trigger 1 lawyer/legal document,
     Trigger 2 named regulator or legal channel, Trigger 3 quoted law,
     Trigger 4 demand phrase) [RR-FAST]
THEN destination = Regulatory Response (RR), regardless of the original complaint.
     Discrimination (S9.2) is always RR (timeline split in Module 6).
ELSE continue to G3.
```

Note: RR is not a Safety team and not a goodwill team. RR never outranks Safety (§2B rule 1).

### 1.4 Gate 3: Non-Safety Routing (Trust, Claims, Resolutions / On Trip)

Only reached when no Universal Exclusion (G0), no Part 1 Safety reason (G1), and no RR fast trigger (G2) applies.

| Category (Part 2) | Category name | Destination family (S8 one-liner and sections) |
|---|---|---|
| 1 | On-Trip & Listing Issues (Guest) | On Trip → Resolutions (Module 5) |
| 2 | Problems with Guests (Host) | Resolutions (Module 5) |
| 3 | Booking, Paying & Resolution Center | Resolutions (Module 5) |
| 4 | Cancellations, Refunds & Payment Methods | Resolutions (Module 5) |
| 5 | Managing Listings, Taxes & Host Payouts | Resolutions (Module 5) |
| 6 | Community Standards, Safety Disputes & Internal Admin | Trust / Claims / Resolutions (Module 5) |
| 7 | Your Account and Reviews | Trust / RR / Resolutions (Module 5, Module 6) |

Gate 3 is evaluated as a list of matched concerns. Each matched concern keeps its own reason and team (W-RULE, team counting).

### 1.5 Gate 4: Fallback

```
IF   no G0, G1, G2, or G3 match
THEN write: No Known Contact Reason
     Contact reason name: No Known Contact Reason (Unclassified / General Inquiry).
     Never force a nearby reason to fill the gap. If nothing matched, say nothing matched.
     Never route No Known Contact Reason to Safety. Never write an escalation on it.
     It is NOT a Safety classification.
```

Examples that land here (verbatim): vague one-word greetings ("Hello", "Help"), app or technical bugs unrelated to account compromise, general tax form questions (W-9/1099/VAT), hypothetical policy questions such as Superhost status or co-hosting splits, wrong-number inquiries, and vague post-case thank-you replies.

This step never overrides a genuine match.

### 1.6 Multi-Concern Winner Rules (W-RULE, §2B)

Exactly ONE contact reason is written per concern set. Stop at the first rule that decides.

```
W1  SAFETY BEATS NON-SAFETY, ALWAYS.
    IF any Safety reason matches THEN the written reason is that Safety reason.
    A non-urgent Safety reason still beats an urgent Non-Safety, Trust, RR, or On Trip concern.
W2  AMONG SAFETY REASONS: use the Section 2 tiers (Module 1.2). Highest severity wins.
    Physical violence beats Neighbor complaint even when the violence happened at a party.
    Hidden camera beats an undisclosed security camera.
    Violent threats beat Abusive behavior.
W3  AMONG NON-SAFETY CONCERNS (no Safety reason matching):
    the winner is the reason that best describes WHY the person contacted us,
    NOT the loudest or the most expensive fact mentioned.
    Example: guest opens with "the aircon is broken" and later mentions a dirty bathroom
    → Broken or missing amenities.
W4  TIE: if two reasons sit at the same level and neither clearly explains the contact,
    the one with the more immediate consequence if unaddressed wins.
```

Where the other concerns go (losing concerns are still classified):

```
- DESTINATIONS ARE COUNTED PER TEAM, NOT PER CALL.
  Each team with a real match is listed ONCE, with its own reason.
- IF any Safety reason matched → Safety is always one of the listed teams and comes FIRST.
  Safety owning the Safety piece does not erase a separate service issue in another team's remit.
- A Non-Safety concern that genuinely matches its own team is listed against that team,
  even when a Safety concern is also present.
- A team is listed ONLY when it has a real match.
  Never list a team to fill the block. Never infer a team from a concern that did not match.
- Typical shape: one Safety reason plus one Resolutions reason.
- Never two reasons for the same team.
```

Recurring patterns (verbatim logic):

```
P1  Assault + party                 → Physical violence (#17). Physical violence outranks
                                      Community disturbance under §2, so the party does not win.
P2  Gas leak + cockroach complaint  → Gas Leaks (#12). The pest issue is a real but losing
                                      On Trip concern.
P3  Hidden camera + listing materially
    differs from photos             → Hidden camera in a listing (#9). The misrepresentation is a
                                      separate Trust matter and does not outrank it.
P4  Refund demand + dirty listing, no Safety reason
                                    → IF asking for money → refund-related reason.
                                      IF asking for the place to be cleaned → Messy or dirty listing.
                                      Same facts, different reason, purely on what they asked for.
P5  Host says "punched" about a wall → Host damage protection, NOT Physical violence.
                                      Physical violence requires harm or threatened harm to a person
                                      or an animal. Property damage is a money concern.
P6  "Threatened to kick us out" over a service animal
                                    → Reporting discrimination, NOT Violent threats and stalking.
                                      A conditional consequence about the reservation is not a
                                      statement of intent to injure.
```

WHAT NEVER HAPPENS (hard fail list):

```
X1  Two reasons written as one, joined by "and", a slash, or a comma.
X2  A reason written for a concern that did not match any definition.
X3  A losing Safety concern reclassified as Non-Safety because a bigger Safety reason won.
X4  A Non-Safety concern escalated to Safety solely because it arrived in the same call
    as a Safety concern.
X5  A property-damage claim classified as Physical violence.
X6  A reservation consequence classified as a threat of violence.
```

### 1.7 Multi-Part Call Escalation (§4)

```
IF   a call/thread begins as Non-Safety (e.g., refund request, lock issue, noise complaint)
AND  later captions reveal a Safety trigger (e.g., violent threat, hidden camera, physical
     assault, gas leak)
THEN classification IMMEDIATELY becomes the Safety reason.
     The earlier Non-Safety concern becomes a LOSING concern under W-RULE.
```

Same-thread upgrade example (§3 #13): insults (#7) followed by "I will find your house" upgrades to #8 in the same update.

### 1.8 Escalation Status Line (ESC-LINE, §7 and S1–S3)

```
ESC-1  Every Safety contact reason escalates the SAME WAY, whatever its severity.
       No tiers, no variants, no exceptions. Call and written case are identical.
ESC-2  Status line text (exact): "Escalate to Safety"
ESC-3  Exception line (exact): "Escalate to Safety, non-urgent"
       Used for: Guest refuses to check out (Safety #6 variant; always non-urgent).
       See Conflict C-03 on this row.
ESC-4  NEVER write the word "ESC" and NEVER write the word "warm" on the line.
       No tier number, no warm transfer, no second element, at any point, for any reason.
ESC-5  Suicide and self-harm (#23) ONLY: do not warm, only disengage.
       Never warm transfer. Never keep the caller on the line. Never hand the call to anyone.
       Disengage the call, then escalate in writing as "Escalate to Safety".
       This rule belongs to #23 ONLY. Do NOT copy it to Privacy violation or any other reason.
ESC-6  Privacy violation is NOT a disengage reason. It is "Escalate to Safety", written the same
       as every other reason.
ESC-7  Ignore the "Premium Support, Services, or Experiences cases" mapping branch (not us).
       Ignore the "Non-safety teams to Safety transfer mapping" entirely (do not read or quote).
       Use ONLY the DISPATCH TRANSFER MAPPING → "All other cases" branch.
ESC-8  A ghosting appeal that does NOT meet Safety transfer criteria is NOT an escalation.
       It goes to Safety Appeals per the Appeal account suspension workflow.
ESC-9  Always state in case notes: the contact reason, whether the reservation is active or
       inactive, and what the reporter needs. Trust returns a case to the inbox if the contact
       reason is not valid.
```

Safety Destination Table (S2, verbatim rows; every Safety reason, in every case, urgent or not):

| Reason (Contact Reason) | Destination line |
|---|---|
| Hidden camera in a listing | Escalate to Safety |
| Missing person | Escalate to Safety |
| Trafficking or exploitation | Escalate to Safety |
| Drugs ONLY when the report references distribution, trafficking, production, or manufacture | Escalate to Safety |
| Security camera or recording device in a private space such as a bedroom or bathroom | Escalate to Safety |
| Physical privacy intrusions (Privacy violation) | Escalate to Safety |
| Other listing safety concern (Listing safety - Hazards with incident or injury) | Escalate to Safety |
| Harassment and insults (Harassment and threats - Abusive behavior) | Escalate to Safety |
| Drugs, for possession, cultivation, drug use or consumption, or offering drugs | Escalate to Safety |
| Reporting a party or event (Community disturbance) | Escalate to Safety |
| Neighbor complaint | Escalate to Safety |
| Sexual assault and misconduct (Sexual misconduct) | Escalate to Safety |
| Death of a user | Escalate to Safety |
| Dangerous animal | Escalate to Safety |
| Intimate partner violence (Domestic violence) | Escalate to Safety |
| Listing safety - Gas leaks | Escalate to Safety |
| Neglect and endangerment | Escalate to Safety |
| Physical violence (Physical assault) | Escalate to Safety |
| Sex work | Escalate to Safety |
| Restricted and prohibited listings | Escalate to Safety |
| Restricted and prohibited service or experience | Escalate to Safety |
| Suicide and self-harm | Escalate to Safety |
| Threatening behavior and stalking | Escalate to Safety |
| Weapon(s) reported, weapons and dangerous objects | Escalate to Safety |
| Hosting safety for services and experiences | Escalate to Safety |
| Security camera or recording device NOT in a private space | Escalate to Safety |
| Guest refuses to check out | Escalate to Safety, non-urgent |

Quick table (S3, verbatim):

| What you have | Line |
|---|---|
| Any Safety reason | Escalate to Safety |
| Guest refuses to check out | Escalate to Safety, non-urgent |

Severity never changes the destination. Trafficking is always urgent and still goes to Safety.
Never soften the urgency label, and never add a tier to it.


---
