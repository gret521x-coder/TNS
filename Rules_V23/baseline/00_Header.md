# Rules V22: Decision-Tree & Lookup Architecture (Gemini-Optimized)

Source: `Rules V22 XML.txt` (`<rules version="V22" type="classification_reference">`), read in full (1,641 lines).
Architecture: 6 modules, executed top to bottom. Each rule has one canonical block, referenced by ID elsewhere.
Notation: `[ID]` = canonical block. `#N` = Safety reason number (Part 1). `§` = source section. `Q1`–`Q6` = Section Q definition sets.
Conventions: `IF ... THEN` = gate logic. `→` = destination. Quoted strings = exact output strings (verbatim).

Canonical ID index (single source of truth):

| ID | Canonical block | Lives in |
|---|---|---|
| G0 | Universal Exclusion (Safety Ghosting) | Module 1 |
| G1 | Safety evaluation, all 24 reasons | Module 1 (index), Module 4 (detail) |
| G2 | Regulatory Response fast triggers | Module 1 (gate), Module 6 (detail) |
| G3 | Non-Safety routing, 7 categories | Module 1 (gate), Module 5 (detail) |
| G4 | No Known Contact Reason | Module 1 |
| W-RULE | Multi-concern winner rules (§2B) | Module 1 |
| ESC-LINE | Escalation status line (§7, S1–S3) | Module 1 |
| SPLIT-GUN | Gunshots / weapons aim test (§3 #12) | Module 2 |
| SPLIT-HAR | #7 vs #8 harassment vs threats (§3 #13) | Module 2 |
| SPLIT-NOISE | Noise / neighbor / party split (§3 #10, #11) | Module 2 |
| SPLIT-CAM | Cameras and monitors (§3 #8, §8, §L) | Module 2 |
| SPLIT-OVR | Checkout overstays (§3 #4) | Module 2 |
| SPLIT-HAZ | Hazards vs broken amenities (§3 #3, #6, #7) | Module 2 |
| SPLIT-REP | Host vs guest reporter split (§2B, §3 #11, §R1, §S8) | Module 2 |
| URG | Urgency labels and active reservation engine | Module 3 |
| PROBE | Frontline probing and trauma guardrails (§5) | Module 3 |
| Q1–Q6 | Section Q definition sets | Module 2 |
| ON-TRIP | 14 On Trip contact reasons, check-in, SLA, evidence, refunds | Module 5 |
| RR-FAST | S9.1 four fast triggers | Module 6 |

---

