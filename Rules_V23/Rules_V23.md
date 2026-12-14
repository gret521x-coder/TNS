# Rules V23 — Single File (organized by Contact Reason)

## V22 header (verbatim)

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


Each Safety contact reason has three parts: **Definitions & general information**, **Where to transfer**, and the exact reason name. Status line for every Safety reason: `Escalate to Safety` followed by the exact Contact Reason name shown in that reason's "Where to transfer" block. No tier numbers appear on any status line. Open point: the separator between the status and the name, and the `, non-urgent` wording for #6, are listed in Master_Prompt_V23_Resolutions.md (OQ-06).

Source of text: V22 Module 4 (verbatim), reorganized. Non-Safety, On Trip, and RR sections are still in their V22 form and are reorganized in later steps.

## Part 2 — Safety Contact Reasons (1 to 24)

## MODULE 4: MASTER SAFETY DIRECTORY (Reasons #1–#24)

Schema per reason (exact fields): `ID | Exact Contact Reason | Captures | Excludes | Severity Tiers | Unconfirmed Fact to Check`.
Each reason also carries its Destination line (1.8) and its Urgency (Module 3).
Shared canonical blocks are referenced, not repeated: Section A (community severity) lives in #2; Section D (injury) lives in #4; Section H (hazard guide) lives in #13; Q1 and Q3 live in Module 2.4.

### 4.0 Index

| ID | Exact Contact Reason | Destination line | Urgency |
|---|---|---|---|
| 1 | Community disturbance - Neighbor complaint | Escalate to Safety | Active → URGENT; inactive → NON-URGENT |
| 2 | Community disturbance - Reporting a party or event | Escalate to Safety | Active → URGENT; inactive → NON-URGENT |
| 3 | Dangerous animal | Escalate to Safety | Active/inactive split; injury split (mapping exception) |
| 4 | Death of a user | Escalate to Safety | ALWAYS URGENT |
| 5 | Drugs | Escalate to Safety (both branches) | Active → URGENT; inactive → NON-URGENT |
| 6 | Guest violation of listing access rules (Guest refuses to check out) | Escalate to Safety, non-urgent | ALWAYS NON-URGENT |
| 7 | Harassment and threats (Abusive behavior) | Escalate to Safety (S2 name: "Harassment and insults") | NOT automatically urgent; active → URGENT; inactive → NON-URGENT |
| 8 | Harassment and threats (Violent threats & stalking) | Escalate to Safety (S2 name: "Threatening behavior and stalking") | ALWAYS URGENT |
| 9 | Hidden camera in a listing | Escalate to Safety | Active → URGENT; inactive → NON-URGENT |
| 10 | Hosting safety for services and experiences | Escalate to Safety | Service/Experience → URGENT (3.4) |
| 11 | Intimate partner violence | Escalate to Safety (S2 name: "Intimate partner violence (Domestic violence)") | ALWAYS URGENT |
| 12 | Listing safety - Gas leaks | Escalate to Safety | ALWAYS URGENT |
| 13 | Listing safety - Hazards with incident or injury | Escalate to Safety (S2 name: "Other listing safety concern") | Active → URGENT; inactive → NON-URGENT |
| 14 | Missing person | Escalate to Safety | Active → URGENT; inactive → NON-URGENT |
| 15 | Neglect and endangerment | Escalate to Safety | Active → URGENT; inactive → NON-URGENT |
| 16 | Physical privacy intrusions | Escalate to Safety (S2 name: "Physical privacy intrusions (Privacy violation)") | Active → URGENT; inactive → NON-URGENT |
| 17 | Physical violence | Escalate to Safety (S2 name: "Physical violence (Physical assault)") | Active → URGENT; inactive → NON-URGENT; EIP → URGENT |
| 18 | Restricted & prohibited listings or services | Escalate to Safety (S2: "Restricted and prohibited listings"; "Restricted and prohibited service or experience") | Listings: ALWAYS NON-URGENT; service/experience: URGENT |
| 19 | Weapon(s) reported | Escalate to Safety (S2 name: "Weapon(s) reported, weapons and dangerous objects") | Active → URGENT; inactive → NON-URGENT |
| 20 | Security camera or recording device in listing | Escalate to Safety (S2: "...NOT in a private space" / "...in a private space such as a bedroom or bathroom") | Active → URGENT; inactive → NON-URGENT |
| 21 | Sex work | Escalate to Safety | ALWAYS URGENT |
| 22 | Sexual assault and misconduct | Escalate to Safety (contact reason: "Sexual misconduct") | ALWAYS URGENT |
| 23 | Suicide or self-harm | Escalate to Safety (S2: "Suicide and self-harm") + DISENGAGE on call (ESC-5) | ALWAYS URGENT |
| 24 | Trafficking or exploitation | Escalate to Safety | ALWAYS URGENT |

The S2 destination table is the authority for destination lines. Rows 7, 8, 11, 13, 16, 17, 18, 19, 20, and 22 carry the S2 aliases shown. The Part 1 name is the canonical reason name (Conflict C-16).

---

### Section B: Operational Definitions (canonical; referenced by #2, #13, and Module 3.4)
- Offsite Booking: Use of a property listed on Airbnb without an Airbnb reservation (off-platform transactions, VRBO/other platforms, or personal use by owner/friends/family).
- Ongoing Life Safety Incident: Any life safety situation currently happening, continuing to exist, or with potential to develop where Airbnb has an opportunity to influence the outcome.

---


Index: #1 Community disturbance - Neighbor complaint; #2 Community disturbance - Reporting a party or event; #3 Dangerous animal; #4 Death of a user; #5 Drugs; #6 Guest violation of listing access rules (Guest refuses to check out); #7 Harassment and threats (Abusive behavior); #8 Harassment and threats (Violent threats & stalking); #9 Hidden camera in a listing; #10 Hosting safety for services and experiences; #11 Intimate partner violence; #12 Listing safety - Gas leaks; #13 Listing safety - Hazards with incident or injury; #14 Missing person; #15 Neglect and endangerment; #16 Physical privacy intrusions; #17 Physical violence; #18 Restricted & prohibited listings or services; #19 Weapon(s) reported; #20 Security camera or recording device in listing; #21 Sex work; #22 Sexual assault and misconduct; #23 Suicide or self-harm; #24 Trafficking or exploitation.


## #1 Community disturbance - Neighbor complaint

### Where to transfer

- Exact contact reason: Community disturbance - Neighbor complaint
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Community disturbance - Neighbor complaint. Destination: Escalate to Safety.
- Captures: any report of a neighbor complaint about an Airbnb guest, listing, or stay, from ANY reporter (neighbors, HOAs, building management, third parties contacting Airbnb directly, someone submitting the Neighbor Complaint Form, and a HOST relaying a complaint they received). Covers excessive noise, parking nuisances, trespassing, smoking nuisances, excessive trash, chronic disturbance reports, and single-guest disruptions. NO size threshold and NO gathering requirement.
- Host relaying a complaint: still Safety #1. Do not downgrade to Non-Safety. Do not file as House rules violation. The host being the messenger changes nothing.
- Excludes: a report that is a party or event goes to #2 (still Safety). The only thing that drops out of Safety is noise with NO Airbnb connection at all (no listing, no guest, no neighbor complaining about a stay).
- DO NOT USE this reason when:
  - the report has NO Airbnb connection at all (ambient city, traffic, or construction noise with no listing, no guest, and no neighbor complaining about a stay) → Non-Safety: Noise or neighborhood disturbance.
  - BUT if a NEIGHBOR, HOA, building management, or third party reports a disturbance coming from an Airbnb listing or its guest → IS a Neighbor complaint (Safety), even when no party is alleged. "Guests being loud at night" from a neighbour is this reason.
  - a gun is reported fired during the reservation or at the listing → #17 Physical violence.
  - a disruptive gathering or event is happening, a party is currently taking place or recently occurred, or a host reports a party about to happen with substantive evidence → #2.
- Severity tiers: see #2 (§A applies to all community disturbances). Severity decides outcome and notes, never destination.
- Unconfirmed Fact to Check: whether the report is a party or event rather than an individual nuisance (this only decides #1 vs #2, never Safety vs Non-Safety).


## #2 Community disturbance - Reporting a party or event

### Where to transfer

- Exact contact reason: Community disturbance - Reporting a party or event
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Community disturbance - Reporting a party or event. Destination: Escalate to Safety.
- Captures: ANY report of a party, event, or gathering at an Airbnb listing, from any reporter. A party means a gathering of 2 or more people (§A). Includes unauthorized parties, disruptive gatherings, open-invite events, fireworks or firecrackers at unreasonable times, DJs or live bands, large crowds, heavy foot traffic, and a small gathering hosted by one guest.
- Party definition and severity: §A (below, canonical). §A decides how bad the party is. It NEVER decides whether a party is Safety. A party ALWAYS is.
- NOT a party: a single user's own disturbance with no gathering of 2+ people (e.g., 1 guest playing loud music alone). If a neighbor complains → Safety #1. If only the host raises it with no neighbor complaint → Non-Safety guest ground rules per §A.
- NEVER NON-SAFETY: a party or event is always Safety once it meets the 2+ people definition. Never write a party as Noise or neighborhood disturbance, never as House rules violation, never as Guest/Host cancellation.
- SHOTS AT A PARTY: aimed at or fired at a Person, animal, or listing → #17 instead (SPLIT-GUN). Discharged into the air or at an object with nobody aimed at → the discharge maps to Reporting noise or construction, but the gathering is still #2. A gathering where shots are fired is a Severe Disturbance under §A. (See Conflict C-01 on the #2 "Excludes" wording.)
- Excludes: neighborhood disturbance unrelated to a party → #1 or Non-Safety noise route; physical violence during a party → #17 first; gun fired during the reservation or at the listing → #17, never #2.
- BOUNDARIES: do NOT use when:
  - a neighbor, third party, or Airbnb user reports a neighborhood disturbance unrelated to a party → #1 (if a guest is complained about), otherwise the Non-Safety noise route.
  - a gun is reported fired during the reservation or at the listing → #17.
  - the report is host property damage with NO community or neighborhood disturbance and NO disruptive gathering → Host Damage Protection, not Safety.
  - the contact is from a user suspended with a Safety suspension reason → Appeal account suspension.
- SEVERITY (§A, CANONICAL):
```
Community Disturbance: an event, behavior, or action related to an Airbnb listing, user, or co-traveler that unreasonably
  disrupts a community and its members (includes Disruptive Gatherings, Open-Invite Gatherings, Chronic Disturbances).
  Single-user disturbances without a gathering of 2+ people are NOT a party:
    neighbor/HOA/building management/third party complains → Safety #1;
    only the host raises it, no neighbor complaint → Guest Ground Rules (Non-Safety).
Disruptive Gathering: a Community Disturbance caused by a gathering of two or more people at an Airbnb listing.
Open-Invite Gathering: advertised to a large audience (e.g., social media post with the party address, ticket sales/entrance fees).
  EXCLUDES family-friendly events (baby shower, gender reveal, dinner party, family reunion, wedding, 1-year-old birthday)
  UNLESS open-ended invite evidence exists, posts to a closed group, or an invitee brings an uninvited plus-one.
Not a Gathering: disruptive behavior affecting neighbors without a group assembly (e.g., 1 guest blocking a neighbor's driveway,
  1 guest playing loud music late at night, or general host garbage complaints).
CHRONIC DISTURBANCE SIGNALS (any one = chronic):
  1. 2+ shootings at or outside the listing over any period of time;
  2. Police or press reports showing a pattern of Major/Severe Disturbances, or listing known as a "party house";
  3. 2+ reports of a gathering resulting in Severe Injury or death over any period of time;
  4. 3+ violating Community Disturbances (SOP met) in the past year, OR 4+ in the past two years with at least 2 reported by neighbors (not just the host);
  5. 5+ neighbor complaints in the past year from at least two different neighbors/households (two spouses in the same house = one neighbor report).
SEVERE DISTURBANCE: a Community Disturbance resulting in Severe Injury or death (excluding natural causes), OR a Severe Safety Incident
  (immediate account removal criminal/violent conduct, gunshots fired, or behaviors causing immediate fear for safety;
  no-contact/moderate physical violence without a weapon generally does not qualify).
MAJOR DISTURBANCE: any of the following (DEFAULT TO MINOR IF UNCLEAR):
  - Significant Neighborhood Damage (structural collapse, multiple broken windows, widespread graffiti);
  - Law enforcement arrests or police clearing the house of party-goers (beyond a simple visit);
  - Excessive Noise of an egregious and prolonged nature (prolonged loud late-night outdoor music, protracted outdoor screaming/shouting,
    DJ equipment/live band with amplified sound, multiple neighbor/city noise complaints over one weekend, or setting off
    fireworks/loud firecrackers in the yard/driveway at an unreasonable/unexpected time);
  - 100+ participants at a party (or 50+ participants broken up by police, even without arrests);
  - Excessive Trash with large amounts strewn into neighboring properties;
  - Trespassing involving access to a neighbor's residential home structure (e.g., going onto a neighbor's porch to drink/smoke);
  - Four (4) or more Minor Disturbance indicators combined in aggregate.
MINOR DISTURBANCE: less egregious disturbances, including:
  - Excessive Noise with mitigating factors (lowered upon request, reasonable time of day, Bluetooth speaker at 10 PM,
    porch talking/laughing at 11:30 PM, animated stories 9–11 PM, or unverified "all night" noise reports);
  - Minor Neighborhood Damage (e.g., "teepeeing");
  - Trespassing onto a neighbor's clearly delineated yard/property WITHOUT entering the home structure;
  - Excessive Trash visible to community but confined to the listing property or neighbors' trash bins;
  - Smoking Nuisance (outdoor smoking where prohibited, or indoor smoking drifting into neighboring units;
    indoor smoking reported ONLY by host is Guest Ground Rules);
  - Parking Nuisance (parked in prohibited area, on neighbor's property, or blocking neighbor's driveway/access).
NON-VIOLATING EXAMPLES (Disturbance Factors):
  Noise: short arguments (<15 mins); normal porch conversation at 10:30 PM without music; dinner party laughter at 6 PM;
    daytime kids playing in yard/pool at 3 PM; noise only through adjacent walls; car alarm chirp/dropped pan; quiet luggage
    loading at 6:45 AM; brief sports cheering; vacuum cleaner/leaf blower.
  Trash: trash inside listing not visible outside; overflowing trash inside designated bins; food/alcohol boxes inside trash areas.
  Damage: damage solely to the listing itself; purely accidental damage (unimpaired driver accidentally knocking over a mailbox).
  Parking: numerous cars parked legally on street or listing driveway; car extending slightly over driveway without blocking it.
  Trespassing: occasionally walking across a yard to retrieve a frisbee; accidentally going to the wrong neighbor's door to check in.
```
- Unconfirmed Fact to Check: approximate number of attendees; whether the event is ongoing; whether any physical violence, weapons, or severe property damage has occurred. For a host saying a party is about to happen, the test is SUBSTANTIVE EVIDENCE that it will happen soon, on an active reservation or on the day of check-in.


## #3 Dangerous animal

### Where to transfer

- Exact contact reason: Dangerous animal
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active/inactive split; injury split (mapping exception)

### Definitions and general information

- Contact reason: Dangerous animal. Destination: Escalate to Safety.
- Captures: wild or domesticated animal that attacked, bit, or injured a person, pet, or farm animal; presence of an uncontained or undisclosed Domesticated Dangerous Animal (e.g., venomous snake, constrictor, wolf, alligator, bull, horse) or Wild Dangerous Animal (e.g., bear, cougar, cobra) on the listing property; or vermin/pests causing physical injury (EXCLUDING bed bugs).
- Excludes: non-injurious pests or bed bugs (Non-Safety: Pests in listing); barking, growling, or fear of a dog without attack/injury; pet allergies; animal abuse (#17 Physical violence); animal neglect (#15 Neglect and endangerment).
- Severity tiers (§C, canonical):
```
Aggressive Animal: a Domesticated Animal (dog, cat, farm animal) that UNPROVOKED attacked/bit/injured a person, another Domesticated
  Animal, or a farm animal. EXCLUDES benign growling/jumping, large dog breeds with no attack history, or a startled cow accidentally
  knocking someone over.
Domesticated Dangerous Animal: a Domesticated Animal under host/guest control capable of causing Severe Injury due to size, strength,
  toxicity, venomousness, or unpredictable character (e.g., pet alligator, Burmese python/constrictor, wolf, bull, farm horse).
  EXCLUDES standard dogs, cats, cows, pigs, chickens, rabbits, squirrels, garden snakes.
Wild Dangerous Animal: a non-domesticated local Wild Animal capable of causing Severe Injury (e.g., bear, cougar, coyote, wild cobra,
  swamp alligator) that is LIKELY TO COME ONTO THE LISTING PROPERTY ITSELF ("Around a reservation": yards, driveways, docks, shared
  courtyards/hallways). EXCLUDES public beaches, parks across the street, or public sidewalks.
Reasonable and Appropriate Safety Measures: safeguards suited to the risk (e.g., locked escape-proof terrarium with warning signage in a
  restricted room). For Wild Dangerous Animals, host disclosure in the listing is generally sufficient.
  Unsecured venomous/constrictor pets, or inadequate fencing for a kept wolf, are VIOLATIONS.
Injury severity: use the #4 block (§D) for Severe / Moderate injury classification.
```
- Urgency: active/inactive split with injury split (the one mapping exception, 3.7).
- Unconfirmed Fact to Check: whether the animal made physical contact or caused an injury; whether the animal is domesticated/controlled or wild, and properly disclosed/secured.


## #4 Death of a user

### Where to transfer

- Exact contact reason: Death of a user
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Death of a user. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: reports from a user, co-traveler, host, law enforcement, or third party that a guest or host has died or become incapacitated (unconscious, in a coma, or unable to communicate/make decisions) during or in connection with an Airbnb reservation.
- Excludes: threats of death (#8 Violent threats); suicidal ideation/attempts (#23 Suicide or self-harm).
- Severity tiers (§D, CANONICAL for #3, #4, #13, #17):
```
DEATH OF A USER: report that a guest/host died or became incapacitated during a reservation, OR user/3rd party witnessed
  death/incapacitation during a reservation.
INCAPACITATION: user is unconscious (e.g., coma) or unable to communicate or make decisions.
SEVERE INJURY: injury generally requiring overnight hospitalization. Examples: deep open wounds, dismemberment, crushing,
  multiple bone fractures, fractured spine/hip/pelvis, open/compound fractures or fractures requiring surgery,
  suffocation/poisoning causing loss of consciousness, brain bleeding/hemorrhaging, severe third/fourth-degree burns,
  internal organ damage, spinal cord injury, anaphylaxis/heat stroke/dehydration requiring hospitalization.
  TREAT ANY GUNSHOT WOUND AS A SEVERE INJURY.
MODERATE / NON-SEVERE INJURY: injury generally requiring treatment NOT involving an overnight hospital stay. Examples: minor cuts/scrapes,
  first/second-degree burns, sprains, bruises, dislocated shoulder, simple finger/toe fractures not requiring surgery,
  mild concussion without loss of consciousness, stitches with same-day release, black eye, mild-to-moderate allergic reaction, sunburn.
```
- Unconfirmed Fact to Check: whether emergency services/law enforcement are on scene; whether the reservation is currently active.


## #5 Drugs

### Where to transfer

- Exact contact reason: Drugs
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (both branches)
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Drugs. Destination: Escalate to Safety, on both branches:
  - Drugs ONLY when the report references distribution, trafficking, production, or manufacture → Escalate to Safety.
  - Drugs for possession, cultivation, drug use or consumption, or offering drugs → Escalate to Safety.
- Captures: possession, use, cultivation, production, or distribution of Illicit Drugs (e.g., cocaine, heroin, meth, psilocybin, ayahuasca, peyote) or Cannabis (Marijuana >= 0.3% THC or Hemp < 0.3% THC) where prohibited by local law, house rules, or in common spaces; any drug activity in Designated Countries (Singapore, Malaysia, Indonesia, Korea); or drug paraphernalia left accessible.
- Excludes: cigarette/marijuana ODOR alone with no active drugs or paraphernalia found (Non-Safety: Messy or dirty listing); accidental exposure/poisoning causing injury (#13 Listing safety - Hazards with incident or injury).
- Severity tiers (§E, canonical):
```
Drugs: Illicit Drugs (non-cannabis drugs not prescribed by a medical professional, including entheogenic drugs: Heroin, Methamphetamine,
  Psilocybin, Ayahuasca, Peyote, Cocaine) and Cannabis (Marijuana >= 0.3% delta-9 THC and Hemp < 0.3% delta-9 THC).
PROHIBITED ACTS:
  Possession (identifiable drugs and/or Paraphernalia)
  Cultivation (growing Cannabis, Opium Poppy, Coca)
  Production (chemical synthesis or extraction)
  Distribution (shipping, receiving, packaging for profit/incentive)
  ... where Prohibited by Local Law (State Law in US), in ANY Common Space (shared kitchen, living room, hallway, laundry, pool),
  or ANYWHERE in Designated Countries (Singapore, Malaysia, Indonesia, Korea).
```
- Unconfirmed Fact to Check: whether identifiable drugs or paraphernalia are physically present or observed (not odor alone); whether the area is a shared common space.


## #6 Guest violation of listing access rules (Guest refuses to check out)

### Where to transfer

- Exact contact reason: Guest violation of listing access rules (Guest refuses to check out)
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety, non-urgent
- Urgency: ALWAYS NON-URGENT

### Definitions and general information

- Contact reason: Guest refuses to check out (S2/S3 name). Part 1 name: Guest violation of listing access rules. Destination: Escalate to Safety, non-urgent. ALWAYS NON-URGENT.
- Captures: guests overstaying checkout by 36 hours or more; guests explicitly refusing to vacate the property after checkout or cancellation; unauthorized occupants refusing to leave; guests accessing strictly prohibited/locked areas of a property (when not mapping to Physical privacy intrusions).
- Excludes: overstays under 36 hours with no refusal to leave (Non-Safety: Guest overstaying checkout); outside stranger forced entry (Break-in under #13).
- Non-Safety counterpart (S6, Resolutions): host reports of early or late check-in/checkout, keys missing or late, a guest who checked in an hour or more early, has not checked out by the agreed time, or has not returned keys within an hour of checkout → Resolutions, workflow Guest violation of listing access rules. Safety (#6) wins when its definition is met (W1).
- Severity tiers: none. Trigger = 36h+ overstay OR explicit refusal to vacate (SPLIT-OVR #4).
- Unconfirmed Fact to Check: exact number of hours past checkout; whether the guest has explicitly refused to leave.


## #7 Harassment and threats (Abusive behavior)

### Where to transfer

- Exact contact reason: Harassment and threats (Abusive behavior)
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Harassment and insults")
- Urgency: NOT automatically urgent; active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Harassment and threats (Abusive behavior). Destination: Escalate to Safety (S2 name: "Harassment and insults"). Urgency: NOT automatically urgent.
- Captures: offensive, intimidating, demeaning, or malicious conduct NOT involving violent threats: targeted insults/profanity, slurs, contacting someone after being asked to stop (including via new accounts), doxxing/sharing PII publicly, contacting someone's workplace/family, sustained insulting messages (2+ days or high-volume bursts like 20+ messages in 4 hours), manipulated photos, knowingly false coercive claims, or refusing to return belongings until a demand is met.
- Excludes: direct or indirect threats of physical violence or property damage (#8); general frustration not directed at an individual; negative reviews or review disputes ("extortion" buzzwords without real blackmail/PII threats → Non-Safety: How Airbnb reviews work); legitimate threats of legal/regulatory action.
- Severity tiers (§F, canonical):
```
HARASSING BEHAVIOR: offensive, intimidating, or malicious conduct more severe than insults causing reasonable psychological/emotional
  harm: contacting after a clear no-contact request (including creating new accounts); doxxing/sharing PII or private messages
  publicly; contacting/threatening to contact workplace/friends/family (EXCLUDES asking for an Airbnb supervisor); sustained
  insulting messages over 2+ days or high-volume bursts (e.g., 20 messages in 4 hours); publishing manipulated photos to
  shame/harm; knowingly false claims to coerce action (false police/media/lawsuit threats to force cancellation; EXCLUDES false
  refund claims to CS); holding belongings hostage. EXCLUDES mutual heated arguments, prolonged CS frustration, legitimate
  legal threats, or negative reviews.
INSULTS AND DEMEANING CONDUCT: demeaning/belittling comments mocking intelligence, appearance, job, or personal traits
  ("moron," "ugly," "fat," "no wonder you work in a call centre") or targeted profanity ("F*ck you"). EXCLUDES general
  frustration ("This is f*cking ridiculous").
```
- Common misroutes: see SPLIT-HAR M1–M7 (Module 2.1 #13).
- Unconfirmed Fact to Check: exact words or conduct used (open-ended); whether PII was shared or no-contact boundaries were crossed; whether any physical or property threat was implied.


## #8 Harassment and threats (Violent threats & stalking)

### Where to transfer

- Exact contact reason: Harassment and threats (Violent threats & stalking)
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Threatening behavior and stalking")
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Harassment and threats (Violent threats & stalking). Destination: Escalate to Safety (S2 name: "Threatening behavior and stalking"). Urgency: ALWAYS URGENT.
- Captures:
  - DIRECT threats: credible/actionable explicit statements of intent to inflict pain, injury, or property damage, including threats with a weapon or threats to travel to an office/listing.
  - INDIRECT threats: implied harm ("watch your back," "I know where you live," or gun emojis during a dispute).
  - STALKING: following, monitoring, showing up uninvited at home/workplace, repeated unwanted contact/gifts causing fear for safety.
- Excludes: non-violating ill-will ("I hope karma gets you," "I hope you die"); conditional self-defense statements; clear exaggerations ("my parents will kill me"); accidental public crossing without monitoring intent.
- Severity tiers (§F, canonical):
```
DIRECT THREATS: explicit verbal or non-verbal statement of intent to inflict pain, injury, or property damage against the reporter or
  someone/something closely related (including threats while holding a weapon, sending a realistic gun photo during a dispute,
  threats to burn down a house, threats from a distance stating intent to travel/show up, or threats directed at CS/Airbnb offices).
  MUST be credible/actionable (face-to-face, immediate reporting/cutting off contact, or steps taken to carry out).
  If unactionable/distant with NO intent to travel, or reporter continued routine contact → treat as INDIRECT THREAT.
  Excludes clear exaggerations ("my parents will kill me").
INDIRECT THREATS: implicitly threatening communication without explicit harm statements ("You better let me in or else," "Remember,
  I know where you live," "It would be a shame if something happened to your family/property," "I'd watch my back," texting a gun
  emoji during a dispute). EXCLUDES conditional self-defense ("If you push me, I'll make you regret it") and wishing ill-will
  ("I hope you die," "Karma will catch up with you").
STALKING: subjecting someone to Harassing Behavior to the point of reasonable fear for safety: showing up at or monitoring
  home/workplace/known locations without consent; repeated unwanted calls/texts/social media contact (EXCLUDES repeated CS
  outreach); or unwanted gifts/letters/packages. EXCLUDES accidental public crossing or contact via law enforcement/legal counsel.
```
- Escalation rule: SPLIT-HAR and §4 apply. #8 wins over #7 when both are present.
- Unconfirmed Fact to Check: ask the caller to describe in their own words the exact words or actions used, and whether the threat was face-to-face or accompanied by intent to travel.


## #9 Hidden camera in a listing

### Where to transfer

- Exact contact reason: Hidden camera in a listing
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Hidden camera in a listing. Destination: Escalate to Safety.
- Captures: any camera or audio/video recording device intentionally disguised, concealed, or hidden inside everyday objects or structures (e.g., smoke detectors, clocks, air purifiers, outlets, vents, mirrors) anywhere inside or outside a listing.
- Excludes: visible/non-concealed indoor cameras or undisclosed exterior cameras (#20); disclosed exterior cameras in general outdoor areas (Non-Safety: Permitted).
- Precedence: beats #20 (W2: hidden camera beats an undisclosed security camera). Hidden camera + listing that materially differs from its photos → #9 wins; the misrepresentation is a separate Trust matter (P3).
- Severity tiers: no separate tiers. Camera rules: SPLIT-CAM (Module 2.1 #8) and §L (#20).
- Unconfirmed Fact to Check: whether the device is physically hidden/disguised inside another object versus visibly mounted; its exact location.


## #10 Hosting safety for services and experiences

### Where to transfer

- Exact contact reason: Hosting safety for services and experiences
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Service/Experience → URGENT (3.4)

### Definitions and general information

- Contact reason: Hosting safety for services and experiences. Destination: Escalate to Safety.
- Captures: safety incidents, injuries, unsafe equipment, unvetted/high-risk activities, or policy violations occurring during an Airbnb Experience or Service reservation.
- Excludes: standard home stay listing hazards (#13).
- Severity tiers: none stated in source. Urgency: every Service or Experience reservation is URGENT (3.4).
- Unconfirmed Fact to Check: whether the incident occurred during an Experience or Service booking; whether any participant sustained an injury.
- Note: #10 is NOT in the §2 tier list. Apply W4 tie rules (Conflict C-08).


## #11 Intimate partner violence

### Where to transfer

- Exact contact reason: Intimate partner violence
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Intimate partner violence (Domestic violence)")
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Intimate partner violence (S2: "Intimate partner violence (Domestic violence)"). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: physical violence, sexual violence (including reproductive coercion), stalking, or threats of physical violence (including rampaging, throwing objects, or hitting/kicking walls during an argument) committed by or against an Intimate Partner in connection with an Airbnb reservation; AND a Survivor continuing to travel/host with an Abuser after prior warning.
- Excludes: violence or threats between non-intimate partners (strangers, neighbors, or standard host/guest disputes) → #17 or #8.
- Severity tiers (§G, canonical):
```
INTIMATE PARTNER VIOLENCE: abuse or aggression used on one's Intimate Partner, including physical or sexual acts of violence or verbal threats of violence.
IPV PHYSICAL VIOLENCE: hitting, kicking, biting, slapping, pulling, punching, choking, beating, scratching, pinching, hair-pulling, stabbing,
  shooting, drowning, burning, hitting with an object (including non-consensual "rough play"), forcible physical restraint (locking/blocking
  in a room, holding down), forcing drug/alcohol use, or threat with a weapon.
IPV SEXUAL VIOLENCE: any unwanted physical, verbal, or non-verbal sexual act without express consent or by force/coercion, including
  reproductive coercion (preventing contraception, forcing pregnancy or abortion).
IPV STALKING: monitoring/showing up at an Intimate Partner's home/workplace/known locations, repeated unwanted contact, or unwanted
  gifts/packages causing fear for safety.
SURVIVOR CONTINUED TO TRAVEL OR HOST WITH ABUSER: second report of IPV involving the same Survivor and Abuser AFTER previously asking the
  Survivor not to travel/host together. (If the Accused shows up WITHOUT the Survivor's consent, it is NOT a violation by the Survivor.)
THREATS OF PHYSICAL VIOLENCE (IPV): threatening to hurt/kill an Intimate Partner, children, family, or pets, or Rampaging (throwing objects,
  hitting/kicking walls, doors, or inanimate objects during an argument).
```
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint and do NOT ask investigative questions (PG-3).


## #12 Listing safety - Gas leaks

### Where to transfer

- Exact contact reason: Listing safety - Gas leaks
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Listing safety - Gas leaks. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: active gas leaks, strong smell of gas, sounding carbon monoxide (CO) alarms, or faulty gas appliances (stove, boiler, water heater) leaking gas or fumes during an active OR inactive reservation (UNLESS guest-caused or disproven).
- Excludes: listings smelling musty, "funny," or smelling like cigarette/marijuana smoke (Non-Safety: Messy or dirty listing); gas stove/igniter failing to light with NO gas smell or leak (Non-Safety: Broken or missing amenities).
- Severity tiers: a reported or suspected gas leak is a SEVERE HAZARD (Q2 gas leak table, Module 2.4). Not a violation if proven false, caused by guest negligence (e.g., the guest leaving the stove on), or if professional documentation confirms no leak.
- Unconfirmed Fact to Check: whether there is an active smell of gas or a CO alarm sounding.


## #13 Listing safety - Hazards with incident or injury

### Where to transfer

- Exact contact reason: Listing safety - Hazards with incident or injury
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Other listing safety concern")
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Listing safety - Hazards with incident or injury (S2: "Other listing safety concern"). Destination: Escalate to Safety.
- Captures: listing, amenity, or common-space safety hazards (structural collapse, high falls >30", drowning, electrical shock, fire, toxic fumes/pesticides, contaminated water, widespread black mold, faulty furniture/shattered glass, or outside stranger break-ins) that resulted in an actual incident, exposure, or physical injury.
- Excludes: proactive reports of UNINJURED Moderate or Severe Hazards (non-incident; see SPLIT-HAZ #6 and Part 2 Category 6); severe injury/death on an inactive/completed reservation (Part 2 Category 6, Historical Injury / Property Damage Claims); defective door/window locks, unsecured safes, or standard broken appliances with NO break-in or injury (Non-Safety: Broken or missing amenities).
- Severity tiers (§H and Q2, canonical hazard guide):
```
BREAK-IN: purposeful unauthorized entry or attempted entry from outside into the listing by someone not associated with the reservation
  or listing (even if nothing is taken; host collusion = account removal). EXCLUDES entry/accidental intrusion by authorized persons
  (cleaner, property manager, prior guest with keys/codes); neighbor entry without theft (→ Physical privacy intrusions #16);
  break-ins facilitated by guest negligence (leaving door unlocked).
INHERENT HAZARDS: high fall hazards (>30 inches / 76.2 cm: unfenced cliff, balcony without railing, stairs without banisters) and
  drowning hazards (accessible pools, ponds, rivers, lakes). Pools missing drain covers = suspend until installed & disclosed;
  balconies/stairs without railings/banisters must be structurally stable and disclosed; broken railings/banisters or 2nd-floor wall
  holes must be fixed (no disclosure needed once fixed). Properly maintained and disclosed inherent hazards resulting in injury/drowning
  without malfunction are NON-VIOLATING.
8-CATEGORY HAZARD COMPARISON GUIDE:
  1. Structural
     - Severe: visibly cracked/broken/rotting roof rafters or support beams; severe roof sagging and water damage; ceiling with large
       cracks and falling plaster; large hole in 2nd-floor floor; deteriorated deck with rotting floorboards.
     - Moderate: uneven pavement with slip risk; countertop or tiles with chipped sharp edges creating a scrape/cut hazard.
     - Non-Violating: peeling paint; small superficial ceiling cracks; visible dry water stains without active leak; slightly uneven
       flooring/minor squeaks; small chips/cracks in tiles or countertops.
  2. Fire & Electrical
     - Severe: paper/cardboard/fabrics stacked against space heater or radiator; solvents/aerosols stored directly above a gas stove;
       outdated, unplugged, or faulty smoke/CO alarm or fire extinguisher; extension cords used as permanent wiring; broken electric
       fence causing electrocution.
     - Non-Violating: properly stored firewood; cleaners stored away from heat; smoke detector with low battery warning but still
       functional; normal temporary use of extension cords/power strips without overloading; non-functioning electric fence.
  3. Toxic Poisoning & Fumes
     - Severe: heavy indoor pesticide spraying without proper ventilation; pesticide powder applied along floors/counters; unlabeled
       pesticide containers left behind by host/exterminator; inability to ventilate an area with pervasive paint or chemical fumes.
     - Moderate: short exposure to paint or bleach fumes.
     - Non-Violating: evidence of professional pest control with proper ventilation/cleanup; standard household cleaners stored under
       sink in sealed containers; smell of paint/cleaning supplies with ability to ventilate by opening windows.
  4. Contamination & Mold
     - Severe: well water confirmed contaminated with E. coli/fecal bacteria or floodwater entering water system; sewage backing up into
       sinks/showers/tubs or methane gas backing up through drains; hot tubs/spas with poor sanitation, filtration, or unsafe temperatures;
       large areas of black mold covering walls/ceilings/HVAC outside normal bathroom areas (or linked to illness).
     - Non-Violating: tap water with slight cloudiness/discoloration/odor without confirmed contamination; toilet that occasionally runs/needs
       double flushing; slow drain with gurgling; pool/hot tub with slightly cloudy water but proper chemical balance and maintenance records;
       shower mildew cleanable with household products; musty basement smell from humidity without significant mold.
  5. Crushing Hazards
     - Severe: teetering or visibly leaning bookshelf/wardrobe not attached to wall; improperly secured overhead shelving.
     - Non-Violating: sturdy four-legged unattached furniture; slightly loose small decorative shelf or cabinet doors without fall risk;
       wall-attached tall bookshelf or wall-mounted TV that wobbles slightly.
  6. Utility & Appliance
     - Severe: gas boiler with expired/out-of-date service sticker; gas stove/oven leaking gas; fireplace/wood stove with blocked chimney
       causing indoor smoke/fumes; gas water heater installed without proper exhaust ventilation; electrocution from shower head; damaged
       bathroom outlet near water sources.
     - Non-Violating: appliances with up-to-date service records and minor cosmetic wear; water heater near but not past replacement date;
       dishwasher not draining properly; loud refrigerator; poorly functioning electric stove or stove not igniting properly with NO gas
       leak; fireplace with minor soot buildup and clear airflow; properly functioning bathroom outlets.
  7. Fall, Trip & Slip
     - Severe: wobbly or deteriorating railing on outdoor staircase; staircase with missing or broken steps >30" from floor; unsecured rug on
       slippery hardwood at top of stairs.
     - Moderate: uneven pavement, cracked walkways, or lifted paving stones in driveway/entrance path; slippery bathroom floor/shower/tub due
       to lack of bath mat/anti-slip surface; unsecured rug on slippery hardwood in high-traffic area.
     - Non-Violating: well-maintained walkways with minor cosmetic cracks; winter weather slip conditions where preventative requirements were
       met; bathroom slip/fall with no faulty objects; stair slip where appropriate handrail exists and stairs have no defects; carpeted
       staircase; slightly wrinkled but secured rug.
  8. Faulty Furniture & Glass
     - Severe: pressure cooker with faulty seal creating explosion risk; folding or Murphy bed with broken locking mechanism.
     - Moderate: cookware with loose handles creating burn risk; folding table with faulty locking mechanism; furniture/wall with exposed
       sharp jagged cut edges; shattered glass shower/tub door; large glass door/window with visible cracks that could shatter; broken glass
       on floor/countertop.
     - Non-Violating: pots/pans with minor scratches; folding chair that locks securely; rounded/covered furniture corners; intact glass
       fixtures with minor scratches; normal furniture wear.
Q2 Severe rule applies to all eight categories: a risk that could reasonably result in Severe Injury or death is Severe even if the
  reported outcome is Moderate. Full Q2 detail: Module 2.4.
```
- Unconfirmed Fact to Check: whether anyone suffered an actual physical injury, exposure, or break-in; whether the reservation is currently active.


## #14 Missing person

### Where to transfer

- Exact contact reason: Missing person
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Missing person. Destination: Escalate to Safety.
- Captures: reports that a guest, host, or co-traveler has disappeared or cannot be located under concerning circumstances, or welfare checks involving law enforcement or family/emergency contacts.
- Excludes: standard check-in communication delays or unresponsive host/guest (Non-Safety: Can't reach host/guest).
- Severity tiers: none stated in source.
- Boundary (SPLIT-REP #5): unresponsive at check-in or communication delay → Non-Safety; true disappearance, welfare concern, or law enforcement involvement → #14.
- Unconfirmed Fact to Check: how long the person has been unreachable; when and where they were last seen; whether law enforcement has been contacted.


## #15 Neglect and endangerment

### Where to transfer

- Exact contact reason: Neglect and endangerment
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Neglect and endangerment. Destination: Escalate to Safety.
- Captures: a Caregiver leaving a Child (<18), Vulnerable Adult, or animal without appropriate care/supervision, or exposing them to clear danger in connection with a reservation (e.g., unattended child/animal in a hot car, accessible firearms/chemicals/medications, drunk driving with a minor, abandonment, withholding urgent medical care, animal hoarding, or caregiver kidnapping).
- Excludes: brief one-time accidents with immediate corrective action; non-abusive supervision (e.g., 6-year-old inside watching TV while caregiver is by the pool; teen unsupervised overnight); active physical assault (#17).
- Severity tiers (§I and Q5, canonical; Q5 definitions and worked examples in Module 2.4):
```
CORE: Caregiver leaves a Child (<18), Vulnerable Adult, or animal without appropriate care/supervision or exposes them to dangerous conditions.
CRITICAL ESCALATION DEFINITIONS: Kidnapping of a Child or Vulnerable Adult; Child Sexual Abuse Material (CSAM → #24).
ACCIDENTS VS NEGLECT: brief one-time mistake with immediate corrective action (running inside for lockbox code, realizing car window is
  up, immediately returning for dog) = non-violating Accident. Leaving a Vulnerable Individual or animal exposed to clear danger without
  supervision = Neglect/Endangerment. Default to Moderate Neglect if Severe is unclear.
SEVERE — ENDANGERMENT (Account Removal):
  Violating: drunk driving with a Vulnerable Individual aboard; pointing a firearm at a Vulnerable Individual "as a joke"; leaving hazardous
    substances, medications, firearms, or chemicals within a Child's reach; animal fighting.
  Non-Violating: smoking a cigarette near a Child; dog left briefly in a temperature-controlled vehicle during a short errand.
SEVERE — SEVERE NEGLECT (Account Removal):
  Violating: leaving an infant/toddler unattended in a hot car; leaving an animal in a hot car needing medical assistance; abandonment
    with no clear plan to return; withholding urgent medical attention (epi-pen, insulin) resulting in Severe Injury; hypothermia/heat
    stroke from exposure without clothing/shade/water; failing to treat an obviously broken bone; animal hoarding (overcrowded/unsanitary).
  Non-Violating: leaving a 6-year-old inside watching TV for an hour while Caregiver is outside by the pool; leaving a 9-year-old alone
    for 2 hours asleep at night; Caregiver briefly crossing street for a ball while 1- and 2-year-olds are in a gated indoor area.
MODERATE — MODERATE NEGLECT (Final Warning):
  Violating: leaving a 10-year-old unsupervised overnight (7:00 PM–7:00 AM); leaving an animal unattended in a hot car (no medical
    assistance needed); leaving a dog alone for a day without water; failing to administer non-emergency medication for an extended period;
    relying on host for extended childcare without consent.
  Non-Violating: leaving a teen unsupervised overnight (7:00 PM–7:00 AM).
```
- Unconfirmed Fact to Check: age/vulnerability of the individual or animal; duration and conditions of exposure; whether the reservation is currently active.


## #16 Physical privacy intrusions

### Where to transfer

- Exact contact reason: Physical privacy intrusions
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Physical privacy intrusions (Privacy violation)")
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Physical privacy intrusions (S2 name: "Physical privacy intrusions (Privacy violation)"). Destination: Escalate to Safety. NOT a disengage reason (ESC-6).
- Captures: unpermitted entry into any Non-Shared Space (occupied or unoccupied bedroom, bathroom, entire-home stay) or unauthorized access to Personal Items by an affiliated or known party (host, co-host, cleaner, property manager, neighbor, or mistaken overlapping guest), as well as peeping/spying into private spaces or two-way mirrors.
- Excludes: forced/attempted unauthorized entry from outside by an unassociated stranger (Break-in under #13); presence in shared common spaces; post-checkout entry after reservation end; legitimate emergency intervention; prior documented consent; or host arrival within 1 hour of check-in for innocent greeting/prep.
- Severity tiers (§J, canonical; definitions in Module 2.4 Q3):
```
SEVERE (Account Removal / Permanent Listing Removal for Pro Hosts): forcing open a bedroom door; picking a bathroom lock; entering a
  bathroom while someone is showering; deliberately spying through a closed bedroom window; picking a lock to access financial records/medication;
  unlocking a user's phone; installing peepholes/two-way mirrors.
MODERATE (1st: Final Warning & Educate | 2nd: Account Removal): intruding without respect for privacy even with a believed legitimate reason
  (Host enters guest's room in rooms listing to check cleanliness; Host brings property agent to view active entire-place stay; guest knocks
  and enters Host's bedroom without permission; unintentionally entering a private room while someone is naked/engaged in sexual act; Host going
  through pockets of guest's laundry; guest entering off-limits basement to look at stored items).
MINOR (1st–3rd: Warn & Educate | 4th: Chronic Review): innocent or unintentional intrusion (Host enters entire place believing guests haven't
  checked in yet; cleaner enters before checkout believing guests left; Host mowing lawn incidentally sees guest changing; guest in shared
  listing enters occupied bathroom unaware; Host mistakenly gives same door code to two guests or allows overlapping early check-in;
  Host arrives within 1 hour after check-in to greet guest, show property, or finish prep).
NO VIOLATION EXCLUSIONS: shared common spaces; Host entering entire-place listing after reservation end (even if guests overstayed);
  legitimate emergency intervention (fire, medical emergency, active party) or law enforcement access; documented prior consent;
  briefly glancing/overhearing while walking past an open door.
```
- Unconfirmed Fact to Check: whether the space was a private non-shared area or shared common space; who entered; whether prior consent or an emergency existed.


## #17 Physical violence

### Where to transfer

- Exact contact reason: Physical violence
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Physical violence (Physical assault)")
- Urgency: Active → URGENT; inactive → NON-URGENT; EIP → URGENT

### Definitions and general information

- Contact reason: Physical violence (Contact Reason: Physical assault). Destination: Escalate to Safety. Urgency: active → URGENT; inactive → NON-URGENT; EIP → urgent by condition.
- Captures: inflicting or attempting to inflict physical harm on another person or animal, or using physical body posture to instill reasonable fear of harm (physical intimidation, e.g., blocking an exit with one's body), including both contact and non-contact attempts. Takes priority over Community Disturbances when occurring during a party. For any Weapon discharge or firearm event, AIM is the test (SPLIT-GUN Step A). Discharged without being aimed at a Person, animal, or listing is NOT this reason → Community disturbance #2.
- Excludes: reasonable self-defense against imminent harm (Q4 three-part test); incidental reflexive physical contact; non-abusive minor parental child discipline; Intimate Partner Violence (#11).
- Core rule: Physical violence requires harm or threatened harm to a person or animal. Property damage is a money concern (W-RULE pattern P5).
- Severity tiers (§K, canonical; definitions in Module 2.4 Q4):
```
SEVERE (Account Removal): physical contact or aggravated Attempt (with or without a weapon) causing or reasonably likely to cause
  Substantial Physical Pain or Severe Injury.
MODERATE (1st: Final Warning | 2nd: Account Removal): physical contact or Attempt causing or reasonably likely to cause Minimal Physical Harm.
MINOR (1st: Warn & Educate | 2nd: Final Warning | 3rd: Account Removal): Physical Acts of Intimidation, no physical contact occurs, but
  physical behavior creates reasonable fear of harm (e.g., blocking an exit with body).
NO VIOLATION EXCLUSIONS: reasonable self-defense against imminent harm; incidental/reflexive reactive contact; non-abusive minor parental
  child discipline; Standard of Proof not met.
```
- Unconfirmed Fact to Check: whether anyone sustained a physical injury; whether the reservation is active; open-ended description request if a broad label was used (PG-7).


## #18 Restricted & prohibited listings or services

### Where to transfer

- Exact contact reason: Restricted & prohibited listings or services
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2: "Restricted and prohibited listings"; "Restricted and prohibited service or experience")
- Urgency: Listings: ALWAYS NON-URGENT; service/experience: URGENT

### Definitions and general information

- Contact reason: Restricted & prohibited listings or services (S2 names: "Restricted and prohibited listings"; "Restricted and prohibited service or experience"). Destination: Escalate to Safety.
- Captures: listings or services offering illegal activities, prohibited dangerous goods, or restricted commercial operations violating Airbnb's Prohibited Listings/Services policy. Note: weapon-specific reports classify as #19.
- Excludes: standard amenity or listing inaccuracy complaints (Non-Safety).
- Urgency: #18 listings ALWAYS NON-URGENT (homes variant only). Service or experience variant URGENT (3.6).
- Non-Safety counterparts: reporting a listing that violates Airbnb's standards (restricted and prohibited listings) → Trust, UNLESS a safety risk is inside the report (user harm, sexual assault → Safety). Restricted and prohibited listings where Airbnb must restrict because of local law or legal risk → RR (S9.7).
- Severity tiers: none stated.
- Unconfirmed Fact to Check: specific prohibited activity or item offered at the listing/service.


## #19 Weapon(s) reported

### Where to transfer

- Exact contact reason: Weapon(s) reported
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2 name: "Weapon(s) reported, weapons and dangerous objects")
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Weapon(s) reported (S2: "Weapon(s) reported, weapons and dangerous objects"). Destination: Escalate to Safety.
- Captures: undisclosed, unsecured, or unlawfully possessed Firearms at a listing; firearms in listings accommodating more than one booking at a time; or improperly/unsafely stored Ammunition, Dangerous Objects (bow and arrow, fireworks, axe), or Non-Lethal Self-Defense Devices (pepper spray).
- Excludes: disclosed and properly Secured (host) or Safely Stored (guest) weapons in an Entire home or single-booking Room listing (permitted); weapon assault, or a firearm aimed at or fired at a Person, animal, or listing (#17 / EIP); a weapon discharged but not aimed at a Person, animal, or listing (Community disturbance, #2 Reporting a party or event); a threat with a weapon and no attempt at physical violence (#8).
- NOTE: a host or guest who discharges a firearm at or near the listing does NOT hold a safely stored or secured firearm, so the storage defense is gone.
- Severity tiers (§O and Q1, canonical; definitions in Module 2.4 Q1):
```
CORE POLICY:
  Firearms: prohibited at listings UNLESS possession complies with applicable laws, Firearms are clearly disclosed, Safely Stored (guest) or
    Secured (host), and the listing accommodates only one booking at a time.
  Ammunition & Dangerous Objects (including bow and arrow, fireworks, or an axe): permitted as long as Safely Stored in a reasonably safe manner.
    Unsecured/improperly stored fireworks → Weapon(s) reported; setting off fireworks disturbing neighbors → Community disturbance
    Excessive Noise; fireworks causing fire/injury → Listing safety #13 / EIP.
  Non-Lethal Self-Defense Devices (including pepper spray): permitted as long as safely stored in a reasonably safe manner.
PERMITTED vs VIOLATING:
  Permitted (Non-Safety): Secured weapon (host) or safely stored weapon (guest) that is disclosed in an Entire home or Room listing
    accommodating at most one booking at a time.
  Violating (Safety): undisclosed, unsecured, or unlawfully possessed firearms; firearms in multi-booking listings; improperly stored
    dangerous objects/ammunition; or active weapon threats/use.
```
- Unconfirmed Fact to Check: type of weapon/object; whether it was disclosed before booking; how/where it is stored; whether the listing accommodates only one booking at a time.


## #20 Security camera or recording device in listing

### Where to transfer

- Exact contact reason: Security camera or recording device in listing
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2: "...NOT in a private space" / "...in a private space such as a bedroom or bathroom")
- Urgency: Active → URGENT; inactive → NON-URGENT

### Definitions and general information

- Contact reason: Security camera or recording device in listing (S2: "Security camera or recording device NOT in a private space" OR "...in a private space such as a bedroom or bathroom"). Destination: Escalate to Safety (both rows).
- Captures: any visible/non-concealed security camera or recording device located inside a listing (except Japan Hotel Business License indoor entryway exception); exterior cameras NOT disclosed prior to booking; cameras monitoring private outdoor spaces (outdoor shower, fenced hot tub) or interior spaces; undisclosed common-area noise decibel monitors or monitors in private spaces; or non-consensual public sharing of recordings.
- Excludes: disclosed exterior cameras in general outdoor spaces or disclosed common-area noise decibel monitors (Non-Safety: Permitted); intentionally disguised/concealed devices (#9).
- Severity tiers (§L, canonical):
```
CONTACT REASONS: Security camera or recording device in listing AND Hidden camera in a listing.
PERMITTED DEVICES (Non-Safety): disclosed outdoor security cameras in general outdoor spaces; disclosed Noise Decibel Monitors in common
  areas; Smart Home Devices; unused/packaged devices; Japan Hotel Business License indoor entryway camera (disclosed); non-recording motion detectors.
PROHIBITED DEVICES (Safety): hidden or indoor security cameras/recording devices (except Japan entryway); exterior cameras NOT disclosed prior
  to booking; cameras monitoring Private Outdoor Spaces (outdoor shower, fenced hot tub) or interior spaces; undisclosed common-area noise
  decibel monitors or any monitor in a private space; non-consensual public sharing of recordings; uncertainty about disclosure timing or
  recording capability; APAC user reporting any undisclosed camera REGARDLESS of reservation status.
```
- Camera disclosure gate and Japan exception: SPLIT-CAM (Module 2.1 #8).
- Unconfirmed Fact to Check: exact placement (indoor vs outdoor, private vs common area); whether it was disclosed prior to booking; whether it can record or transmit audio or video.


## #21 Sex work

### Where to transfer

- Exact contact reason: Sex work
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Sex work. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: provision of sex acts in exchange for money or goods (Sex Work and Solicitation, including Sex Tourism, and guests bringing or attempting to bring a sex worker to a listing, or hosts facilitating); Commercial Pornography production; or Commercial Sex-Related Activities within listings or Services/Experiences globally.
- Excludes: a sex worker using Airbnb solely for normal accommodation without conducting sex work activities; any indication of minors (<18), CSAM, or human/sex trafficking (#24).
- Severity tiers (§M, canonical; definitions in Module 2.4 Q6):
```
CORE: provision of sex acts in exchange for money or goods within listings or Services/Experiences globally (even where legal), including
  Sex Work and Solicitation (Sex Tourism, bringing/attempting to bring a sex worker to a listing, or host facilitating), Commercial Pornography,
  and Commercial Sex-Related Activities.
ESCALATING: any CSAM, Sex Trafficking/Exploitation, Pimping, Pandering, Procuring, Forced/Child Labor, Child Sexual Exploitation, or Human
  Smuggling maps to #24 Trafficking or exploitation.
SOP SIGNALS:
  PRIMARY (meets SOP → Account Removal for Sex Work/Commercial Pornography; 1st Violation Final Warning + Cure & Confirm for Solicitation):
    law enforcement report; accused admission visible to Airbnb; on-platform violation or photo/audio/video recording; credible report of
    solicitation or bringing/facilitating sex worker at listing.
  SECONDARY: 3+ unauthorized guests witnessed; verified active sex ad for same time/location.
  SUPPORTIVE EVIDENCE (3+ signals): 3+ items of sex paraphernalia (condoms/wrappers, sex toys, lubricant); dirty linens/bodily fluid stains;
    cash transaction signs; repeated noise complaints; inconsistent backstory/ID; third-party check-in; privacy rearrangement; or prior Sex Work
    case note/strike.
NON-VIOLATION: sex worker using Airbnb solely for normal travel/accommodation and NOT for sex work activities.
```
- Unconfirmed Fact to Check: whether sexual services or commercial pornography are actively occurring or solicited at the listing; whether any minor (<18) or coercion/trafficking indicators are present.


## #22 Sexual assault and misconduct

### Where to transfer

- Exact contact reason: Sexual assault and misconduct
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (contact reason: "Sexual misconduct")
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Sexual misconduct (Part 1 name: Sexual assault and misconduct). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: any unwanted sexual contact or sexual behavior committed without express consent, or by force, intimidation, manipulation, or coercion, as well as Intentional Indecent Observation.
- Excludes: consensual adult interactions; Intimate Partner Sexual Violence (#11).
- Severity tiers (§N, canonical):
```
CORE: unwanted sexual contact or behavior committed without express consent, or by force, intimidation, manipulation, or coercion,
  plus Intentional Indecent Observation.
SURVIVOR-CENTRIC AND ACCUSED NO-CONTACT RULES:
  - Never question, challenge, or interrogate a Survivor, and never ask for unnecessary or already-provided details.
  - Never contact the accused if the reported violation is Sexual Violence or Intentional Indecent Observation.
  - User platform history (tenure, ratings) must never be used to discredit a report.
```
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint and NEVER question, challenge, or interrogate a Survivor (PG-3, PG-4).


## #23 Suicide or self-harm

### Where to transfer

- Exact contact reason: Suicide or self-harm
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety (S2: "Suicide and self-harm") + DISENGAGE on call (ESC-5)
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Suicide and self-harm (S2 name). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- CALL HANDLING (the ONLY reason with a disengage rule): Do not warm, only disengage. Never warm transfer a Suicide or self-harm call. Do not keep the caller on the line and do not hand the call to anyone. Disengage the call, then escalate in writing as "Escalate to Safety". This disengage rule belongs to Suicide and self-harm ONLY. Do NOT copy it to Privacy violation or to any other reason.
- Captures: any explicit or implied threat, expression of intent, or active attempt of suicide or self-harm by a guest, host, or co-traveler in connection with an Airbnb reservation or support interaction.
- Excludes: hyperbolic idioms ("my parents are going to kill me") or wishing ill-will on someone else (#7/#8).
- Severity tiers: none stated.
- Unconfirmed Fact to Check: current physical location/reservation status ONLY if needed for emergency dispatch; do NOT interrogate the caller (PG-6).


## #24 Trafficking or exploitation

### Where to transfer

- Exact contact reason: Trafficking or exploitation
- Status line: Escalate to Safety, followed by the exact Contact Reason name above
- Destination line (V22): Escalate to Safety
- Urgency: ALWAYS URGENT

### Definitions and general information

- Contact reason: Trafficking or exploitation. Destination: Escalate to Safety. Urgency: ALWAYS URGENT. Do not close as a duplicate.
- Captures: Human Trafficking (including Forced Labor and Sex Trafficking), Pimping, Pandering, or Procuring, Child Labor, Child Sexual Exploitation, Human Smuggling, and Child Sexual Abuse Material (CSAM) in connection with an Airbnb reservation or user.
- Excludes: consensual adult sex work without trafficking/exploitation indicators (#21).
- Severity tiers: Q6 (Module 2.4), including the Child definition, all definitions, all primary and secondary signals, and hotspot geographies (note only, not a rule by themselves).
- Trust counterpart: "Child exploitation imagery review" is a Trust contact reason. Never download, store, or distribute the content, never request visual confirmation, and do not transfer the reporter's case (S4). See Conflict C-27.
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint; do NOT ask proactive questions to determine a survivor's identity if not provided; NEVER request, share, download, or screenshot CSAM (PG-5).
---


---

## PART 1 — ENGINE: Pipeline, Splitter Tests, Urgency (verbatim from V22 Modules 1–3)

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

## MODULE 2: CANONICAL SPLITTER TESTS (The Grey-Area Resolvers)

Each splitter below is ONE canonical block. Other modules reference it by ID.
Order of evaluation inside Module 2 follows the source numbering (§3 #1 to #16).

### 2.1 Grey-Area Tie-Breakers (§3, 16 Critical Boundaries)

#### #1 Shared Living Space / Cancellation Requests
```
IF   request to cancel/refund over unexpected shared living spaces, or host presence in common areas
THEN Non-Safety: I'm uncomfortable with this reservation
     UNLESS intentional unauthorized entry into a private non-shared space is CONFIRMED
     → then Safety #16: Physical privacy intrusions.
```

#### #2 Fake Reviews, Review Manipulation & "Extortion" Buzzwords
```
IF   claims of fake bookings, fake reviews, review manipulation,
     or words like "extortion" describing rating/review disputes
     AND NO actual threat of violence, NO doxxing/PII exposure, NO coercive blackmail
THEN Non-Safety: How Airbnb reviews work
     NEVER Safety #7 or #8 (never Harassment & Threats).
```

#### #3 Defective Locks, Safes & Standard Amenities vs. Life-Safety Equipment
```
IF   malfunctioning/defective door locks, sliding glass door locks, window locks,
     unsecured safes, TVs, washers/dryers, or air conditioners
     AND NO break-in or injury
THEN Non-Safety: Broken or missing amenities (strictly).
IF   faulty or incorrectly maintained life-safety equipment
     (smoke alarms, carbon monoxide alarms, fire extinguishers)
THEN Listing Safety (Severe Hazard) → Safety #13 (if incident/injury) or uninjured hazard route (see #6).
```

#### #4 Checkout Overstays
```
IF   overstay < 36 hours AND NO explicit refusal to vacate
THEN Non-Safety: Guest overstaying checkout.
IF   overstay >= 36 hours  OR  any explicit refusal to vacate
THEN Safety #6: Guest violation of listing access rules.
     Urgency: ALWAYS NON-URGENT (Module 3). Destination line: "Escalate to Safety, non-urgent".
```

#### #5 Unresponsive Users vs. Missing Persons
```
IF   unresponsive host/guest at check-in, or communication delays
THEN Non-Safety: Can't reach host/guest.
IF   true disappearance, welfare concern, or law enforcement involvement
THEN Safety #14: Missing person.
```

#### #6 Listing Hazards vs. Broken Items
```
IF   recognized Moderate or Severe Hazard (Module 4, #13 hazard guide)
     AND NO physical incident or injury
THEN uninjured listing safety risk (non-incident)
     → Part 2 Category 6: Uninjured Listing Safety Hazards / Prohibited Content.
     → Destination family: On Trip for homes defect; Trust for proactive hazard report with no incident (see Conflict C-18).
IF   hazard caused an actual physical incident, injury, shock, fire, or break-in
THEN Safety #13: Listing safety - Hazards with incident or injury.
IF   general broken amenities or minor cosmetic wear with NO safety risk
THEN Non-Safety: Broken or missing amenities.
```

#### #7 Odors & Smoke
```
IF   musty, cigarette, or marijuana smell ALONE
THEN Non-Safety: Messy or dirty listing.
IF   active possession, consumption, cultivation, production, or distribution of
     Cannabis or Illicit Drugs
THEN Safety #5: Drugs.
IF   strong smell of gas, faulty gas appliances leaking gas, or sounding CO alarms
THEN Safety #12: Listing safety - Gas leaks.
```

#### #8 Cameras & Noise Monitors
```
IF   disclosed exterior security camera in general outdoor spaces
     OR disclosed common-area noise decibel monitor
THEN Non-Safety: Permitted.
IF   undisclosed exterior camera
     OR camera monitoring private outdoor space (e.g., outdoor shower, fenced hot tub)
     OR any INDOOR camera (except Japan Hotel Business License entryway exception)
THEN Safety #20: Security camera or recording device in listing.
IF   intentionally disguised or physically concealed device
THEN Safety #9: Hidden camera in a listing.
```
Camera disclosure gate (§8, canonical):
```
- Disclosure can ONLY cure a security camera in a general outdoor space that is in plain sight.
- Standard hosts: disclose in Listing editor > Guest safety > Safety devices, naming the location.
- Software-connected hosts: disclose in the listing description, naming the camera,
  its location, and whether it records.
- A welcome message, chat, or in-stay note NEVER counts.
- "cameras outside" is NOT specific enough.
- Disclosure NEVER cures any of the following:
    * any indoor camera (an enclosed garage counts as indoor)
    * any camera pointed into a private space
    * any camera pointed into an indoor common area or entryway
    * a private outdoor space such as an enclosed shower or hot-tub enclosure
    * an exterior camera not in plain sight
    * a hidden camera
    * a decibel monitor in a bedroom, bathroom, or sleeping area
```

#### #9 Threats vs. Abusive Behavior
```
IF   threats to leave a bad review, contact media/regulators, or pursue legitimate legal remedies
THEN Non-Safety (Legal or media threat workflow; see RR-FAST for legal triggers).
IF   targeted insults, slurs, demeaning personal attacks, doxxing/PII sharing,
     or knowingly false coercive claims
THEN Safety #7: Harassment and threats (Abusive behavior).
IF   direct or indirect threats of physical harm, property destruction, or stalking
THEN Safety #8: Harassment and threats (Violent threats & stalking).
```

#### #10 Street Noise vs. Neighbor Complaints vs. Parties
```
IF   neighborhood disturbance UNRELATED to a party, event, or gathering
     (includes ambient city, traffic, or construction noise)
     AND no Airbnb connection (no listing, no guest, no neighbor complaining about a stay)
THEN Non-Safety: Noise or neighborhood disturbance.
IF   ANY party or event report meeting the §A gathering definition (2 or more people), from ANY reporter
THEN Safety #2: Community disturbance - Reporting a party or event.
IF   ANY neighbor complaint, whoever relays it, including a single-guest disturbance with no gathering
THEN Safety #1: Community disturbance - Neighbor complaint.
RULE: A party and a neighbor complaint can NEVER be written as Non-Safety.
      §A decides the party's severity, NEVER its destination.
```
Bridge to #11 (Host-relayed reports): see SPLIT-REP.

#### #11 Neighbor complaint is Safety no matter who relays it
```
IF   neighbor, HOA, building management, third party, OR a HOST relaying a complaint received
     about their GUEST raises a neighbor complaint about a GUEST
THEN Safety #1: Community disturbance - Neighbor complaint.
     Do NOT downgrade to House rules violation.
     Do NOT treat as a cancellation request first.
IF   guest or host describes ambient city/traffic/construction noise
     AND no neighbor complaint AND no party reported
THEN Non-Safety: Noise or neighborhood disturbance. (The ONLY noise outcome that stays Non-Safety.)
```

#### #12 Gunshots: aimed decides the reason (AIM is the test, not whether the gun went off)
```
STEP A  Gun AIMED at a Person, an animal, or a listing, OR a shot fired at someone
        (including shooting at someone and MISSING)
        → Safety #17: Physical violence, Contact Reason Physical assault.
        Armed/aggravated branch. ALWAYS URGENT.
STEP B  Weapon discharged but NOT aimed at a Person, an animal, or a listing
        → NOT Physical violence.
        The Physical violence article places it in Community disturbance (#2 Reporting a party or event).
        Examples from the article: shooting a gun into the air as part of a celebration,
        or shooting cans in a backyard.
        Raising a stakeholder notification is an internal step, NOT a contact reason.
        Written as: No Safety Concern + Contact Reason "Reporting noise or construction" (Non-Safety).
        NOT a Safety escalation. NO "Escalate to Safety" line. (See Conflict C-01 and C-02.)
        IF the same report also contains a neighbor complaint or a party,
        THAT part is still Safety under #1 and #2 and MUST be written as such.
STEP C  Undisclosed or unsecured firearm, or projectile, PRESENT but NOT used, fired, or pointed at a Person
        → Safety #19: Weapon(s) reported (NOT Physical violence).
STEP D  Threat with a Weapon and NO attempt at physical violence
        (holstered weapon, or weapon held but not swung)
        → Safety #8: Harassment and threats (NOT Physical violence).
Ladder summary:
  aimed or shot at someone      = #17 Safety
  discharged but not aimed      = Reporting noise or construction, Non-Safety
  present but not used/fired/pointed = #19 Safety
  brandished as a threat only   = #8 Safety
Weapon fired for fun or as a game, not aimed at a person, animal, or listing
  → Community disturbance workflow per the Weapons article (Non-Safety noise route if no gathering/neighbor complaint).
```

SHOOTING INSIDE A PARTY, order of operations (canonical, applies inside #12):
```
1. Aimed at or fired at a Person, an animal, or a listing, OR a shot that strikes someone,
   including a shot that misses
   → #17 Physical violence, Physical assault. Beats the party every time.
   An ongoing shooting is an Emergency in Progress.
2. Fired but NOT aimed at anyone (into the air in celebration, or at cans)
   → the DISCHARGE maps to Reporting noise or construction,
     but the PARTY DOES NOT.
   A gathering of 2 or more people is still #2 Reporting a party or event.
   The written reason is #2; the discharge is described in the summary paragraph.
   The noise reason NEVER absorbs a party, a gathering, or a neighbor complaint,
   no matter what was fired.
3. Firearm PRESENT at the party but NOT used, fired, or pointed at anyone
   → #19 Weapon(s) reported, and the gathering is still #2.
Severity is a SEPARATE axis from the contact reason:
   §A lists gunshots fired as a Severe Safety Incident.
   A party where a shot goes off is graded a Severe Disturbance whether or not anyone was aimed at.
   That grade drives the outcome and case notes. It NEVER changes which contact reason is written.
```

#### #13 Harassment vs. Threats splitter (#7 vs. #8)
```
DECIDING TEST:
  Does the conduct threaten or imply physical harm to a person, pet, or property,
  OR involve following or monitoring someone?
  NO  → #7 Harassment and threats, Contact Reason: Abusive behavior.
  YES → #8 Harassment and threats, Contact Reason: Violent threats & stalking.
WRONG ROUTE COST: using the wrong one burns an urgent escalation slot on an insult
  OR leaves a real threat sitting in the wrong workflow.
```
Canonical #7 (Abusive behavior): psychological or emotional harm, NO promise of physical harm.
```
- targeted insults, slurs, demeaning personal attacks
- doxxing or sharing PII publicly
- contacting someone after a clear no-contact request, INCLUDING through new accounts
- contacting a workplace or family
- sustained insulting messages over 2+ days, OR 20+ messages in 4 hours
- manipulated photos published to shame or harm
- knowingly false coercive claims
- refusing to return belongings until a demand is met
Contact Reason: Abusive behavior. NOT automatically urgent.
Ask for the exact words used and whether any physical or property threat was implied.
```
Canonical #8 (Violent threats & stalking): ALWAYS URGENT.
```
- any direct or indirect threat of harm to a person, pet, or Airbnb employee or partner
- credible statements of intent to injure or damage property
- threats made while holding a weapon
- realistic gun photos during a dispute
- threats to burn down a house
- threats to travel or show up
- threats aimed at Airbnb offices
- implied harm: "watch your back", "I know where you live", a gun emoji during a dispute
- following, monitoring, showing up uninvited, or repeated unwanted contact or gifts causing fear for safety
Contact Reason: Violent threats & stalking.
```
Common misroutes (canonical):
```
M1  "I'll get you kicked off Airbnb" / "I'll get you fired"  → coercion, NOT physical harm. #7,
                                                              or Non-Safety when only a review dispute.
M2  "I'll sue you" / "I'll go to the media" / "I'll report you to a regulator"
                                                              → legitimate legal or regulatory threat.
                                                              Neither #7 nor #8.
                                                              Route to Legal or media threat workflow, Non-Safety.
M3  "Extortion" about a rating, review, or refund, no threat of violence/doxxing/PII
                                                              → Non-Safety: How Airbnb reviews work.
                                                              NEVER #7 or #8.
M4  "I hope you die" / "I hope karma gets you" / "you'll regret this" (no stated harm)
                                                              → non-violating ill-will. At most insulting
                                                              language under #7, often not a violation.
M5  "I know where you live" / "watch your back" / gun emoji during a dispute
                                                              → implied threat. #8, even with no explicit verb of harm.
M6  Posting someone's address or phone number WITHOUT any accompanying threat
                                                              → PII exposure without threat of harm. #7.
M7  Insulting or threatening an Airbnb employee or partner (call or message)
                                                              → insults are #7; any threat of harm is #8.
Escalation within one thread: insults (#7) + later "I will find your house"
  → upgrades to #8 in that same update (§4).
  When both reasons appear at once, #8 takes priority over #7 (§2 hierarchy).
```

#### Count note
The §3 header reads "16 Critical Boundaries", but the source numbers only items 1 to 13. No items 14 to 16 exist in the source, so none are invented here (Conflict C-09).
Related boundaries are in 2.2 (Host vs. Guest reporter split), 2.3 (Section 8 boundaries), and Module 4 (#16 Physical privacy intrusions, Section J).

### 2.2 Host vs. Guest Reporter Split (SPLIT-REP)

Source: §2B, §R1, §S8, §3 #11, §Section 8, and the HOST UNCONFIRMED rule.

```
IF   reporter is a GUEST reporting a homes issue (cleanliness, accuracy, check-in, communication,
     amenity, bait-and-switch-free issue) within the On Trip scope
THEN On Trip → Resolutions, using one of the 14 On Trip contact reasons (Module 5).
IF   reporter is a HOST reporting the SAME KIND of issue about their own listing or booking
THEN Resolutions. The reason is HOST SIDE.
     Air conditioning, cleanliness, amenity, accuracy, and check-in readiness are
     guest-reported On Trip reasons ONLY. When the host brings them, the case is Resolutions.
IF   reporter is a HOST relaying a neighbor/HOA/building management complaint about their GUEST
THEN Safety #1: Community disturbance - Neighbor complaint (see SPLIT-NOISE #11).
IF   reporter is a HOST and the host says the place cannot be used
     (broken air conditioner, failed repair, no water, no power, listing taken off the platform,
      double booking, or any other reason the stay cannot go ahead)
THEN Contact Reason: I'm unable to host a reservation → Resolutions, workflow Cancellations by host for homes.
     The subject of the defect does NOT matter; the host being unable to host does.
     (See Conflict C-04.)
IF   a HOST report is received
THEN record as UNCONFIRMED in the record and STATE the reason for the marking.
     The host is reporting on someone else's conduct; the fact is unverified at classification time.
     NEVER record a host-relayed fact as confirmed.
Reporter decides the path, not the subject matter (§R1).
```

Reporter-decides rule (§S8):
```
- A GUEST reporting a homes issue → On Trip.
- A HOST reporting the same kind of issue → Resolutions.
- "I'm uncomfortable with this reservation" is for preference/discomfort, NOT a physical defect.
  Unable to host = factual inability. Uncomfortable = preference. Do not mix them.
  The similar-sounding "I'm no longer able to host this reservation" is a US-only Regulatory Response
  documentation request (creates a separate cancellation case). Do NOT use for an everyday host cancellation.
```

### 2.3 Section 8: Boundary Resolutions (Live Article Items Part 2 Does Not Name)

```
B1  Neighbor alleges the host listing is illegal or unlicensed → Regulatory Response, NOT Safety.
B2  Fraudulent listing → Fraudulent Listings & Behavior, NOT Safety.
B3  Offensive language or images confined to a listing or a travel story → Reporting a listing,
    message, or profile, NOT Safety.
B4  Police involvement with NO reported safety incident AND NO arrest → Law Enforcement contact
    workflow. Do NOT transfer to Safety.
    An officer requesting information about a host, guest, or case → Law Enforcement contact workflow.
B5  Police involvement due to a safety incident OR an unexplained severe injury
    → Safety, urgent, using the matching contact reason, or Physical Violence if nothing fits.
B6  Missing keys OR a standard lock change → Guest Violation of Listing Access Rules PLUS Host Damage Protection.
    A lock change caused by an inactive or closed safety issue where the lock is NOT physically damaged
    → Safety for discretionary loss review.
B7  Camera disclosure gate → see SPLIT-CAM (#8).
```

### 2.4 Section Q Definition Sets (Q1–Q6, canonical lookup)

Q1: Weapons and Dangerous Objects (definitions)
```
Firearms: a device designed to be used as a weapon, from which a projectile is expelled through a
  barrel by the force of an explosion or other form of combustion. Expressly includes pellet guns,
  spring guns, and pneumatic guns.
Firearm replica: a device so substantially similar in coloration and overall appearance to a Firearm
  that a reasonable person would perceive it as a Firearm. Replicas are treated as weapons reported.
Non-functioning Firearm: a Firearm that can no longer discharge Ammunition, by blunting or by deliberate
  malfunction. STILL a weapon reported if undisclosed or unsecured.
Ammunition: a bullet, cartridge, magazine, clip, or projectile capable of being fired from a Firearm.
Dangerous objects: objects that can cause grievous bodily harm (deep cuts, torn members of the body,
  serious damage to internal organs, or fractured or dislocated bones). Examples: fireworks, axes,
  machetes, bows and arrows, BB guns or airsoft guns.
Non-Lethal Self-Defense Device: devices explicitly designed and primarily employed to incapacitate
  assailants, generally with reversible effects, intended to minimize the chance of fatality or
  permanent injury. Examples: mace, tasers, pepper spray, stun guns.
Secured (host firearm): not reasonably accessible to anyone other than the owner or their designees,
  kept in an immovable, opaque, and locked container.
Safely stored (guest firearm): unloaded and locked by a device or container that makes it reasonably
  unfireable or inaccessible to anyone other than the owner or their designees.
Safely stored (ammunition, host or guest): locked in a device or container inaccessible to anyone
  other than the owner or their designees.
Safely stored (non-lethal self-defense devices and dangerous objects, host or guest): kept in a
  reasonably safe manner. Depends on the object. A kitchen knife in a drawer or knife block is reasonably
  safe. An axe in a sheath, or stored where children cannot easily reach it, is reasonably safe.
Unsecured (host) = a firearm that is not Secured.
Unsecured (guest) = a firearm that is not Safely Stored.
Unsecured also covers ammunition, dangerous objects, or non-lethal devices that are not safely stored.
Undisclosed, host: presence of the Firearm, Non-functioning Firearm, or Replica is not clearly disclosed
  in the listing description.
Undisclosed, guest: presence of a Firearm, Non-functioning Firearm, Firearm Replica, or Dangerous Object
  was not disclosed to the host in advance of check-in.
Unauthorized: the host did not consent in the house rules or in advance of check-in, OR the firearm is in
  an Entire home or Room listing that accommodates more than one booking at a time.
A weapon being carried by an individual is NOT secure.
A host or guest who discharges a Firearm at a listing, or in close vicinity to a listing, has a Firearm
  that is NOT Secured and NOT Safely Stored.
DEFINITION Weapon(s) reported: a user or third party reports the presence of an undisclosed or unsecured
  firearm or projectile in the listing, or a weapon being carried by someone associated with the listing.
  Includes replica devices and self-defense devices. THIS IS THE TEST to apply before using the contact reason.
```

Q2: Listing Safety - Hazard Tiers and Definitions
```
Procedure: report hazard type, location, time, current status. Check photos, videos, documents, police
  references; confirm timestamps are consistent. Review listing description, photos, house rules for disclosed
  hazards; check reviews for prior mentions.

SEVERE HAZARD: treat as Severe whenever the underlying risk could reasonably result in Severe Injury or death,
  EVEN IF the reported outcome is only a Moderate Injury. Example: exposed wiring that produced a minor shock is still Severe.
  Structural severe: severely cracked load-bearing walls or ceilings; unstable buildings, roofs, or structures
    at risk of collapse. Peeling paint and hairline cracks are NOT violations without evidence of structural issues.
  Fire and electrical severe: blocked escape routes or insufficient egress; overcrowding or fire hazard;
    combustibles stored near ignition sources; faulty or incorrectly maintained smoke or CO alarms or fire
    extinguishers; missing alarms or extinguishers that were listed or promised; improper electrical installation
    or poor maintenance creating fire or electrocution risk; extension cords used as permanent wiring.
  Toxic poisoning severe: gas leaks or suspected gas leaks; faulty gas appliances; unsafe chemical storage or
    toxic building materials; unsecured drugs such as loose pills; pesticide residue left accessible.
  Contamination severe: contaminated water in a region where that is not common (e.g., sewage backflow into water
    systems, or legionella in hot tubs); unsafe pool or tub water with credible documentation it is likely to
    cause Severe Injury or death; severe mold that poses a significant health risk and requires professional removal.
  Crushing severe: unstable or unsecured heavy objects such as a teetering bookshelf.
  Utility and appliance severe: unsafe gas, heating, or ventilation features, such as a blocked chimney or improper venting.

GAS LEAK TABLE: a reported or suspected gas leak is treated as a Severe Hazard.
  IF proven false OR caused by guest negligence (guest leaving the stove on) → no violation.
  IF professional documentation confirms NO leak → no violation.

MOLD TABLE:
  IF mold linked to illness, described as black mold, or widespread → Severe Hazard.
  IF none of those factors apply AND the report only mentions mold, OR mold is in a high-moisture area
     (kitchen or bathroom) and can be wiped away → outside listing safety → Resolutions under the On Trip Support workflow.

MODERATE HAZARD examples: trip and fall risks under 30 inches or 76.2 centimeters (uneven pavement; unsecured rug
  on slippery hardwood in a high-traffic area); faulty furniture or objects such as loose pan handles creating a burn risk;
  undisclosed unsecured substances likely to cause Moderate Injury; pathogens that may result in mild illness.
  Unsafe water that could result in mild illness is Moderate; credible documentation of a risk of Severe Injury or
  death makes it Severe.

INHERENT HAZARD: a feature inherent to the property that, EVEN WHEN CORRECTLY MAINTAINED, poses a risk of Severe Injury.
  High falls: unfenced cliff, balcony without a railing, stairs without banisters, at heights over 30 inches or 76.2 cm.
  Drowning: a fenced or unfenced pool, pond, river, or lake accessible to guests during the reservation.
INCORRECTLY MAINTAINED INHERENT HAZARD → Severe Hazard, addressed by the host.
  Pool lacking drain covers.
  Balcony without railings that has a crumbling floor.
  Balcony with wobbly or deteriorating railings: once fixed, no disclosure needed (a balcony with functional railings is not an Inherent Hazard).
  Stairs without banisters that have broken steps, or stairs with wobbly banisters: once fixed, no disclosure needed.
  Large hole in a second floor wall: once fixed, no disclosure needed.

EGREGIOUS DISREGARD FOR SAFETY: conscious disregard of known risks, extreme lack of maintenance, or conscious decisions
  that increase safety risks. Can apply IN ADDITION to a Severe Hazard when the host knowingly ignores a risk
  (e.g., ignoring serious safety issues raised in reviews or messages, or credible media reports of recurring unsafe
  conditions such as blocked fire exits).

BREAK-IN examples and policy treatment:
  Forced entry, unclear who did it, WITH evidence of a broken lock OR an otherwise credible report → meets standard of proof.
  Unknown person failing to enter through a window at night, no evidence but a credible reporter history → meets it.
  Unknown person stealing from a guest room, NO sign of forced entry, police report supports the story → meets it.
  Same theft with NO supporting evidence → does NOT meet it.
  Suspected access due to staff error (cleaner leaving a window open) → does NOT meet it.
  Host or cleaner who enters and steals → Physical privacy intrusions (#16), NOT break-in.

ENFORCEMENT LADDER (reference):
  Severe Hazard without Severe Injury or death → cure and confirm, with listing suspension until the risk is addressed.
  Severe Hazard OUTSIDE the listing that guests can avoid through disclosure → cure and confirm until disclosure;
    does NOT count toward the host's total Severe Hazards.
  Moderate Hazard: 1st = inform and educate; 2nd = cure and confirm with warning and policy commitment;
    3rd = cure and confirm with listing suspension.
  Inherent Hazard: undisclosed + correctly maintained = cure and confirm until disclosure;
    undisclosed + incorrectly maintained = cure and confirm until disclosure AND risk addressed;
    disclosed + incorrectly maintained = cure and confirm until the risk is addressed.
  Break-in: 1st = inform and educate the host; 2nd = cure and confirm with investigation for host collusion;
    3rd = listing removal; host collusion = account removal.
```

Q3: Physical Privacy Intrusions - Definitions and Tests
```
Non-shared space: spaces where a guest has EXCLUSIVE use for the duration of a reservation (e.g., an Entire Place listing),
  OR when they are ACTIVELY USING the space (e.g., an occupied shared bathroom intended for one guest at a time in a
  Rooms listing), OR a space the host has explicitly marked or communicated as off-limits.
  Examples: the listing does not offer the kitchen as an amenity → the kitchen is NOT shared.
            House rules say the neighbor's yard is not to be accessed → off-limits.
Consent: giving express permission to another.
Personal Items: property for the exclusive use of its owner (expressly identified or commonly understood as such).
  Includes property locked up or stored away from access: sheds, storage facilities, closed/taped/sealed boxes,
  personal closets or drawers, luggage or purses.
  Includes property not commonly assumed to be shared: host's perfume in the bathroom, a user's wallet in the living room,
  bottles in the liquor cabinet.
  Includes PRIVATE INFORMATION that can identify, contact, or locate a person, or expose confidential information:
    financial details and bank or card information; non-public financial statements or records; security or PIN codes;
    medical details, medications, and diagnoses; identification numbers, government IDs, passport or license numbers;
    professional licensing information; account security details such as passwords, authentication credentials,
    and security questions.
Severe (account removal, and permanent listing removal for Pro Hosts): conducting surveillance with technology that
  captures private actions or information; spying in a non-shared space; accessing personal items by circumventing
  security measures or with clear disregard for privacy; objects intended to aid private observation of a non-shared
  space such as peepholes and two-way or one-way mirrors.
Moderate (first offense final warning and educate; second offense account removal; permanent listing removal for Pro Hosts):
  intruding into a non-shared space in a way that fails to show appropriate respect for privacy, even if the user believed
  there was a legitimate reason for entry; accessing personal items in an incidental or non-intrusive manner.
WHO TO CONTACT AND WHEN:
  Reporter ALWAYS first.
  Accused on an ACTIVE reservation: contacted after the reporter checks out or the service/experience ends, AND after the
    reporter confirms they are safe.
  Accused on an INACTIVE reservation: contacted after the checkout date or after the service/experience ends.
PRIVACY BOUNDARY: if the accused asks who reported them, confirm Airbnb does not share information about the reporting party.
  Do NOT share the reporter's name or contact info, identifying details beyond the reservation tied to the report,
  or the reporter's testimony beyond what is needed to describe the allegation.
```

Q4: Physical Violence - Definitions and Tests
```
Attempt: taking substantial steps toward committing an act of physical violence while the act is not completed.
  Example: swinging or throwing a vase and missing.
Physical Acts of Intimidation: physical behavior that reasonably leads another person to fear for their safety,
  including aggressive physical posturing, invading personal space, and making threatening gestures. This is the MINOR tier.
Incidental and Reactive Physical Contact: contact neither likely nor intended to cause injury, occurring in response to a
  privacy violation (e.g., pushing past someone blocking access to the door; grabbing for a taken phone and knocking a hand).
  NOT a violation.
SELF-DEFENSE: force necessary to protect oneself or one's family from imminent harm, proportional to the threat.
  It is self-defense ONLY IF ALL THREE are true:
    (a) reasonable belief of immediate danger to self or a family member;
    (b) force proportional to the threat;
    (c) force necessary to prevent the harm.
  Examples of self-defense: pushing someone away after being grabbed by the collar; responding to a shove with a shove
    to create distance; a firm shove to create distance from someone who has raised a fist and is within striking range;
    tripping an attacker to buy time to run; restraining another person who is actively trying to punch someone;
    throwing a rock at someone holding a long-range stun gun across a lawn instead of running away; kicking an attacker's
    legs to stop them advancing; pushing someone out of a private room after they entered without permission or refused to leave.
  NOT self-defense: actions after the threat has ended; retaliation; force exceeding the threat; continuing or escalating
    the conflict instead of preventing harm; force in response to a verbal conflict alone.
    Examples: following someone and punching them after they punched first and walked away; slapping someone after an insult;
    responding to a raised fist by escalating with a weapon; continuing to push during an argument instead of walking away.
LEVELS OF HARM:
  Minimal Physical Harm: minimal injuries that do not significantly impact health or well-being, such as a temporary red mark or a scratch.
  Substantial Physical Pain: pain that significantly affects physical comfort or well-being, such as being slapped, punched,
    strangled, or poisoned. The same act can be Substantial for a Child and not for an adult, e.g., a light push.
WEAPON (for physical violence purposes): any object that can be used to inflict harm. Includes inherently weapon-like objects
  (firearms); objects not inherently weapons but used to inflict or attempt harm (rocks, sticks, plates, vases, pots, or pans);
  and using an animal as a weapon by telling it to attack.
INTIMATE PARTNER: a current or former spouse; someone presently or formerly in a state-registered partnership; someone presently
  or formerly in an intimate, romantic, and domestic relationship; or someone with one or more biological or adopted Children
  with the other person.
CAREGIVER: a family member, legal guardian, or individual formally or informally empowered by a family member, court, or other
  authority to look after a Child or animal. Includes a parent, legal guardian, foster parent, conservator or power-of-attorney
  holder, licensed home health aide, hired nanny, babysitter, or pet sitter, AND a co-traveler, friend, or adult sibling who
  agreed to supervise even temporarily. EXCLUDES anyone who has not agreed to any care responsibility, including a host,
  co-traveler, neighbor, or other guest.
ENFORCEMENT LADDER (reference):
  Severe (contact or aggravated Attempt causing or reasonably could cause Substantial Physical Pain) → account removal.
  Moderate (contact or Attempt causing or reasonably could cause Minimal Physical Harm) → final warning on first time; account removal on second.
  Minor (Physical Acts of Intimidation, no contact) → warn and educate first; final warning second; account removal third.
  If a Child is involved in a Moderate or Minor case → consult Community and Product Policy.
  NO VIOLATION where: self-defense; incidental reactive contact; minor child discipline; or the standard of proof is not met.
```

Q5: Neglect and Endangerment - Definitions and Tests
```
ENDANGERMENT: an action by or involving a user that places a Vulnerable Individual or animal in a position where they are
  MORE LIKELY THAN NOT to experience Severe Injury.
  Endangerment INCLUDES: drunk driving with a Vulnerable Individual aboard; kidnapping UNLESS the accused is not a Caregiver;
    exposing a Vulnerable Individual to dangerous illegal activity such as arson or drug use in their presence; leaving hazardous
    substances, medication, firearms, or chemicals within a Child's reach; pointing a firearm at a Vulnerable Individual as a joke;
    unsecured power tools near a Child; a Child unsupervised near an unfenced or elevated drop; animal fighting; keeping a dog
    chained outside in extreme weather.
  Endangerment does NOT include: smoking a cigarette near a Child; no bike helmet; pool swimming with a lifeguard present;
    contact sports without protective gear; briefly stepping away in a safe crowded venue; climbing low playground equipment
    or trees; a dog left in a temperature-controlled vehicle during a short errand.
NEGLECT: failure by a Caregiver to provide necessary food, clothing, shelter, supervision, or medical care to a Vulnerable
  Individual or animal.
  Neglect does NOT include: damaged clothing; non-nutritious food; independent activities appropriate to the individual's
  maturity and physical condition; sunburn from minimal supervision; minor bruises or scrapes from unsupervised outdoor play;
  leaving a pet with a capable host or neighbor; withholding non-essential comforts; briefly leaving a child with a consenting
  capable adult; a Child skipping a meal by choice; momentary distraction during safe independent play; staying up past
  bedtime; ill-fitting but weather-appropriate clothing.
AGE AND NEGLECT DETERMINATION: no single factor, including age, decides whether Neglect occurred. Weigh:
  whether the Vulnerable Individual can help themselves or call for help; the length of the Caregiver's absence and how
  physically close they are; and the environment the individual is left in.
  Worked examples:
    - Caregiver crossing the street to get a ball while 1 and 2 year olds are in a gated area inside the listing
      → momentary departure in a low-risk environment → NO neglect.
    - Caregiver leaving a 10 year old alone overnight with a phone and emergency numbers → lengthy absence, Caregiver
      off property, but the Child can understand risks and call for help → MODERATE Neglect.
    - Caregiver leaving a 5 year old alone in the listing for two hours to run errands → genuine absence, Child too young
      to help themself, absence long → SEVERE Neglect.
MODERATE NEGLECT: neglect by a Caregiver NOT likely to result in Severe Injury. If standard of proof is met but behavior
  does not clearly map to Severe Neglect → treat as Moderate Neglect.
SEVERE NEGLECT: neglect by a Caregiver that has resulted in, or is likely to result in, Severe Injury.
VULNERABLE ADULT: an individual 18 or older with a functional, mental, or physical inability to care for themselves
  (e.g., old age, developmental disability, brain damage, or mental illness).
ENFORCEMENT LADDER (reference): Endangerment and Severe Neglect → account removal. Moderate Neglect → final warning.
  No violation → no enforcement.
CASE SCOPING BEFORE TRIAGE:
  IF reported conduct does not violate this policy → check General information Boundaries for another applicable policy;
    IF none applies → explain the case is closing.
  IF report alleges improper use of a Vulnerable Individual's funds or assets → consult Community and Product Policy.
  IF reporter wants to cancel AND no other policy applies → follow Airbnb-Initiated Cancellations.
```

Q6: Trafficking or Exploitation - Definitions and Signals
```
CHILD: anyone under 18 AT THE TIME OF THE OFFENSE. Presence of a child can be confirmed by ANY of these signals:
  - an individual appearing to be under 18 is present at the reservation
  - any report indicating a child may be involved is taken at face value
  - one of the involved users mentions a child
  - objects suggest a child (clothing, toys, accessories, or food)
  Airbnb treats anyone under 18 as a child REGARDLESS of local age of consent.
HUMAN TRAFFICKING: the accused engages in or facilitates the transport or detention of a person WITHOUT their consent in order
  to exploit them for financial or material benefit. Includes Forced Labor (force, fraud, or coercion to compel work or service)
  and Sex Trafficking (force, fraud, or coercion to compel sexual services).
PIMPING, PANDERING, OR PROCURING: facilitating or promoting Sex Work by arranging contact with customers, taking payment for
  Sex Work, knowingly providing premises for Sex Work, or offering another person's Sex Work services through an escort website.
SEX WORK: providing or intending to provide sex acts in exchange for money or goods as part of a reservation. Includes
  prostitution and escort services and erotic or sensual massages involving contact with erogenous zones.
  Solicitation = soliciting or attempting to solicit Sex Work as a client.
COMMERCIAL PORNOGRAPHY: creating multimedia depicting sexual acts as a performer or production team member in exchange for money
  or goods as part of a reservation. Includes camming and self-produced paid online performances involving sexual acts.
  EXCLUDES boudoir photography and similar services where the subject is the customer and no sexual acts are depicted.
COMMERCIAL SEX-RELATED ACTIVITIES: commercial services online or in person that aim to arouse sexual desire without physical
  sexual interaction. Examples: commercial exotic dancing, modeling, or stripping; sex therapy involving arousal or sexual role-play.
CHILD LABOR: knowingly employing, facilitating, or promoting a child in employment below the local minimum age; forced or
  compulsory labor including hazardous unpaid household services; or debt bondage or serfdom.
  EXCLUDES a child assisting with a family business, household chores, or the non-sex entertainment industry with no signs
  of exploitation or danger.
CHILD SEXUAL EXPLOITATION: knowingly engaging in the sexual exploitation of a child for monetary or non-monetary benefit.
  A child cannot consent; any evidence of consent is not a mitigating factor. Includes sex trafficking of a child, prostitution
  of children, solicitation involving a child, and production or promotion of CSAM.
HUMAN SMUGGLING: facilitating, for financial or material benefit, the smuggling of individuals seeking illegal entry into a
  country (e.g., by accepting payment or providing premises or transportation).
PHYSICAL FORCE (trafficking): use or threat of direct physical contact to limit or prevent free movement, including holding,
  grabbing, dragging, or immediate threat of bodily harm with a weapon.
PHYSICAL RESTRAINTS: equipment limiting free movement, such as duct tape, a gag, handcuffs, legcuffs, ropes, chains, straps,
  locked rooms, or bars on windows.
SURVEILLANCE OR PHYSICAL SECURITY MEASURES: constant, intensive in-person surveillance that effectively prevents a person
  from leaving of their own will.
COERCION PRIMARY SIGNALS: physical restraints or security measures limiting movement; the Survivor appearing heavily intoxicated;
  persistent surveillance; approval needed for basic needs such as using the bathroom or seeking medical treatment; unsafe working
  or living conditions such as poor sanitation or malnourishment or fatigue; physical violence or threats or deception to coerce;
  isolation from family or friends or community support.
FORCED RETENTION PRIMARY SIGNALS: blackmail or threats toward the person or their family; debt bondage or withheld wages or assets;
  withholding ID or personal documents such as a passport or work permit; dependency on an employer tied to legal or immigration
  status; an unclear or unfair contract or recruitment fees; reluctance to speak freely about employment or working conditions.
SEX AD MATCH PRIMARY SIGNALS: an active sex work ad that matches the booking location with strong indicators such as several phone
  numbers; multiple people advertised; different names or ages across ads; an ad posted by a third party; 24/7 service with both
  incall and outcall; extreme no-negotiation or no-condom language; branding tattoos in photos.
SHARED-IDENTIFIER AND BOOKING-BEHAVIOR PRIMARY SIGNALS: a shared device, verified phone number, email address, or payment instrument
  with someone previously removed for exploitation or trafficking; or matching booking behavior with connected ghosted users.
OTHER PRIMARY SIGNALS: a law enforcement report of trafficking, pimping, pandering, procuring, forced labor, or child labor;
  a host, guest, or third-party report with evidence or allegations including photos, videos, or law enforcement contact;
  media reports naming the accused; credible evidence of child labor such as a child working during school hours or late at night.
SECONDARY SIGNALS (must COMBINE to reach the standard of proof): third-party booking with signs of sex work; high velocity of
  last-minute bookings; an individual resisting ID verification by building security where permitted; reports of unapproved
  guests, soiled bedding, condoms, or NSFW items.
EXPLOITATION PRIMARY SIGNALS: any trafficking or sex work signal where the individual is under 18; reports of child sexual
  exploitation material; evidence a person is forcing others to live or work in degrading conditions or using physical or
  psychological violence or control; an adult accompanying an under-18 with signs of sexual behavior or of exploitation such as
  falsely claiming to be a parent; an individual under the local legal working age employed in connection with a listing with
  the family-business exception; a law enforcement report of exploitation.
HUMAN SMUGGLING PRIMARY SIGNAL: credible evidence the number of people staying exceeds maximum occupancy or the stated co-traveler
  count in a hotspot geography; AND a law enforcement report of human smuggling.
  SECONDARY: groups transitioning quickly through a listing in a series of short-term stays.
HOTSPOT GEOGRAPHIES (note in a report; NOT a rule by themselves):
  Sex work hotspots: Montreal, Toronto, Vancouver, El Paso, Las Cruces, Los Angeles, San Francisco, New York, Miami, Las Vegas,
    Oslo, Stockholm, Paris, Madrid, Barcelona, Rio de Janeiro, Sao Paulo, Brasilia, Medellin, Cartagena, Sosua, Monte Cristi,
    Comendador, Barahona, Punta Cana, Santo Domingo, Bangkok, Pattaya, Chiang Mai, Phuket;
    in the Philippines: Manila, Cebu, San Antonio, Tacloban, Angeles, San Fernando, Olongapo, Pangasinan, Baguio City, Lipa City,
    Boracay, Cagayan de Oro, Puerto Princesa, Panglao, and Anilao.
  Human smuggling hotspots: US Southwest border; UK Southeast border; Chiapas Mexico; European points of entry from North Africa or the Balkans.
TRANSFER DESTINATION REMINDER: Trafficking or exploitation is URGENT always and goes to Safety on the non-phone path.
  Do NOT close it as a duplicate.
```

---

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


---

## PART 3 — SHARED CANONICAL DEFINITIONS FOR SAFETY (verbatim from V22 Module 4)

### Section B: Operational Definitions (canonical; referenced by #2, #13, and Module 3.4)
- Offsite Booking: Use of a property listed on Airbnb without an Airbnb reservation (off-platform transactions, VRBO/other platforms, or personal use by owner/friends/family).
- Ongoing Life Safety Incident: Any life safety situation currently happening, continuing to exist, or with potential to develop where Airbnb has an opportunity to influence the outcome.

---

### #1 Community disturbance - Neighbor complaint
- Contact reason: Community disturbance - Neighbor complaint. Destination: Escalate to Safety.
- Captures: any report of a neighbor complaint about an Airbnb guest, listing, or stay, from ANY reporter (neighbors, HOAs, building management, third parties contacting Airbnb directly, someone submitting the Neighbor Complaint Form, and a HOST relaying a complaint they received). Covers excessive noise, parking nuisances, trespassing, smoking nuisances, excessive trash, chronic disturbance reports, and single-guest disruptions. NO size threshold and NO gathering requirement.
- Host relaying a complaint: still Safety #1. Do not downgrade to Non-Safety. Do not file as House rules violation. The host being the messenger changes nothing.
- Excludes: a report that is a party or event goes to #2 (still Safety). The only thing that drops out of Safety is noise with NO Airbnb connection at all (no listing, no guest, no neighbor complaining about a stay).
- DO NOT USE this reason when:
  - the report has NO Airbnb connection at all (ambient city, traffic, or construction noise with no listing, no guest, and no neighbor complaining about a stay) → Non-Safety: Noise or neighborhood disturbance.
  - BUT if a NEIGHBOR, HOA, building management, or third party reports a disturbance coming from an Airbnb listing or its guest → IS a Neighbor complaint (Safety), even when no party is alleged. "Guests being loud at night" from a neighbour is this reason.
  - a gun is reported fired during the reservation or at the listing → #17 Physical violence.
  - a disruptive gathering or event is happening, a party is currently taking place or recently occurred, or a host reports a party about to happen with substantive evidence → #2.
- Severity tiers: see #2 (§A applies to all community disturbances). Severity decides outcome and notes, never destination.
- Unconfirmed Fact to Check: whether the report is a party or event rather than an individual nuisance (this only decides #1 vs #2, never Safety vs Non-Safety).

### #2 Community disturbance - Reporting a party or event
- Contact reason: Community disturbance - Reporting a party or event. Destination: Escalate to Safety.
- Captures: ANY report of a party, event, or gathering at an Airbnb listing, from any reporter. A party means a gathering of 2 or more people (§A). Includes unauthorized parties, disruptive gatherings, open-invite events, fireworks or firecrackers at unreasonable times, DJs or live bands, large crowds, heavy foot traffic, and a small gathering hosted by one guest.
- Party definition and severity: §A (below, canonical). §A decides how bad the party is. It NEVER decides whether a party is Safety. A party ALWAYS is.
- NOT a party: a single user's own disturbance with no gathering of 2+ people (e.g., 1 guest playing loud music alone). If a neighbor complains → Safety #1. If only the host raises it with no neighbor complaint → Non-Safety guest ground rules per §A.
- NEVER NON-SAFETY: a party or event is always Safety once it meets the 2+ people definition. Never write a party as Noise or neighborhood disturbance, never as House rules violation, never as Guest/Host cancellation.
- SHOTS AT A PARTY: aimed at or fired at a Person, animal, or listing → #17 instead (SPLIT-GUN). Discharged into the air or at an object with nobody aimed at → the discharge maps to Reporting noise or construction, but the gathering is still #2. A gathering where shots are fired is a Severe Disturbance under §A. (See Conflict C-01 on the #2 "Excludes" wording.)
- Excludes: neighborhood disturbance unrelated to a party → #1 or Non-Safety noise route; physical violence during a party → #17 first; gun fired during the reservation or at the listing → #17, never #2.
- BOUNDARIES: do NOT use when:
  - a neighbor, third party, or Airbnb user reports a neighborhood disturbance unrelated to a party → #1 (if a guest is complained about), otherwise the Non-Safety noise route.
  - a gun is reported fired during the reservation or at the listing → #17.
  - the report is host property damage with NO community or neighborhood disturbance and NO disruptive gathering → Host Damage Protection, not Safety.
  - the contact is from a user suspended with a Safety suspension reason → Appeal account suspension.
- SEVERITY (§A, CANONICAL):
```
Community Disturbance: an event, behavior, or action related to an Airbnb listing, user, or co-traveler that unreasonably
  disrupts a community and its members (includes Disruptive Gatherings, Open-Invite Gatherings, Chronic Disturbances).
  Single-user disturbances without a gathering of 2+ people are NOT a party:
    neighbor/HOA/building management/third party complains → Safety #1;
    only the host raises it, no neighbor complaint → Guest Ground Rules (Non-Safety).
Disruptive Gathering: a Community Disturbance caused by a gathering of two or more people at an Airbnb listing.
Open-Invite Gathering: advertised to a large audience (e.g., social media post with the party address, ticket sales/entrance fees).
  EXCLUDES family-friendly events (baby shower, gender reveal, dinner party, family reunion, wedding, 1-year-old birthday)
  UNLESS open-ended invite evidence exists, posts to a closed group, or an invitee brings an uninvited plus-one.
Not a Gathering: disruptive behavior affecting neighbors without a group assembly (e.g., 1 guest blocking a neighbor's driveway,
  1 guest playing loud music late at night, or general host garbage complaints).

CHRONIC DISTURBANCE SIGNALS (any one = chronic):
  1. 2+ shootings at or outside the listing over any period of time;
  2. Police or press reports showing a pattern of Major/Severe Disturbances, or listing known as a "party house";
  3. 2+ reports of a gathering resulting in Severe Injury or death over any period of time;
  4. 3+ violating Community Disturbances (SOP met) in the past year, OR 4+ in the past two years with at least 2 reported by neighbors (not just the host);
  5. 5+ neighbor complaints in the past year from at least two different neighbors/households (two spouses in the same house = one neighbor report).

SEVERE DISTURBANCE: a Community Disturbance resulting in Severe Injury or death (excluding natural causes), OR a Severe Safety Incident
  (immediate account removal criminal/violent conduct, gunshots fired, or behaviors causing immediate fear for safety;
  no-contact/moderate physical violence without a weapon generally does not qualify).

MAJOR DISTURBANCE: any of the following (DEFAULT TO MINOR IF UNCLEAR):
  - Significant Neighborhood Damage (structural collapse, multiple broken windows, widespread graffiti);
  - Law enforcement arrests or police clearing the house of party-goers (beyond a simple visit);
  - Excessive Noise of an egregious and prolonged nature (prolonged loud late-night outdoor music, protracted outdoor screaming/shouting,
    DJ equipment/live band with amplified sound, multiple neighbor/city noise complaints over one weekend, or setting off
    fireworks/loud firecrackers in the yard/driveway at an unreasonable/unexpected time);
  - 100+ participants at a party (or 50+ participants broken up by police, even without arrests);
  - Excessive Trash with large amounts strewn into neighboring properties;
  - Trespassing involving access to a neighbor's residential home structure (e.g., going onto a neighbor's porch to drink/smoke);
  - Four (4) or more Minor Disturbance indicators combined in aggregate.

MINOR DISTURBANCE: less egregious disturbances, including:
  - Excessive Noise with mitigating factors (lowered upon request, reasonable time of day, Bluetooth speaker at 10 PM,
    porch talking/laughing at 11:30 PM, animated stories 9–11 PM, or unverified "all night" noise reports);
  - Minor Neighborhood Damage (e.g., "teepeeing");
  - Trespassing onto a neighbor's clearly delineated yard/property WITHOUT entering the home structure;
  - Excessive Trash visible to community but confined to the listing property or neighbors' trash bins;
  - Smoking Nuisance (outdoor smoking where prohibited, or indoor smoking drifting into neighboring units;
    indoor smoking reported ONLY by host is Guest Ground Rules);
  - Parking Nuisance (parked in prohibited area, on neighbor's property, or blocking neighbor's driveway/access).

NON-VIOLATING EXAMPLES (Disturbance Factors):
  Noise: short arguments (<15 mins); normal porch conversation at 10:30 PM without music; dinner party laughter at 6 PM;
    daytime kids playing in yard/pool at 3 PM; noise only through adjacent walls; car alarm chirp/dropped pan; quiet luggage
    loading at 6:45 AM; brief sports cheering; vacuum cleaner/leaf blower.
  Trash: trash inside listing not visible outside; overflowing trash inside designated bins; food/alcohol boxes inside trash areas.
  Damage: damage solely to the listing itself; purely accidental damage (unimpaired driver accidentally knocking over a mailbox).
  Parking: numerous cars parked legally on street or listing driveway; car extending slightly over driveway without blocking it.
  Trespassing: occasionally walking across a yard to retrieve a frisbee; accidentally going to the wrong neighbor's door to check in.
```
- Unconfirmed Fact to Check: approximate number of attendees; whether the event is ongoing; whether any physical violence, weapons, or severe property damage has occurred. For a host saying a party is about to happen, the test is SUBSTANTIVE EVIDENCE that it will happen soon, on an active reservation or on the day of check-in.

### #3 Dangerous animal
- Contact reason: Dangerous animal. Destination: Escalate to Safety.
- Captures: wild or domesticated animal that attacked, bit, or injured a person, pet, or farm animal; presence of an uncontained or undisclosed Domesticated Dangerous Animal (e.g., venomous snake, constrictor, wolf, alligator, bull, horse) or Wild Dangerous Animal (e.g., bear, cougar, cobra) on the listing property; or vermin/pests causing physical injury (EXCLUDING bed bugs).
- Excludes: non-injurious pests or bed bugs (Non-Safety: Pests in listing); barking, growling, or fear of a dog without attack/injury; pet allergies; animal abuse (#17 Physical violence); animal neglect (#15 Neglect and endangerment).
- Severity tiers (§C, canonical):
```
Aggressive Animal: a Domesticated Animal (dog, cat, farm animal) that UNPROVOKED attacked/bit/injured a person, another Domesticated
  Animal, or a farm animal. EXCLUDES benign growling/jumping, large dog breeds with no attack history, or a startled cow accidentally
  knocking someone over.
Domesticated Dangerous Animal: a Domesticated Animal under host/guest control capable of causing Severe Injury due to size, strength,
  toxicity, venomousness, or unpredictable character (e.g., pet alligator, Burmese python/constrictor, wolf, bull, farm horse).
  EXCLUDES standard dogs, cats, cows, pigs, chickens, rabbits, squirrels, garden snakes.
Wild Dangerous Animal: a non-domesticated local Wild Animal capable of causing Severe Injury (e.g., bear, cougar, coyote, wild cobra,
  swamp alligator) that is LIKELY TO COME ONTO THE LISTING PROPERTY ITSELF ("Around a reservation": yards, driveways, docks, shared
  courtyards/hallways). EXCLUDES public beaches, parks across the street, or public sidewalks.
Reasonable and Appropriate Safety Measures: safeguards suited to the risk (e.g., locked escape-proof terrarium with warning signage in a
  restricted room). For Wild Dangerous Animals, host disclosure in the listing is generally sufficient.
  Unsecured venomous/constrictor pets, or inadequate fencing for a kept wolf, are VIOLATIONS.
Injury severity: use the #4 block (§D) for Severe / Moderate injury classification.
```
- Urgency: active/inactive split with injury split (the one mapping exception, 3.7).
- Unconfirmed Fact to Check: whether the animal made physical contact or caused an injury; whether the animal is domesticated/controlled or wild, and properly disclosed/secured.

### #4 Death of a user
- Contact reason: Death of a user. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: reports from a user, co-traveler, host, law enforcement, or third party that a guest or host has died or become incapacitated (unconscious, in a coma, or unable to communicate/make decisions) during or in connection with an Airbnb reservation.
- Excludes: threats of death (#8 Violent threats); suicidal ideation/attempts (#23 Suicide or self-harm).
- Severity tiers (§D, CANONICAL for #3, #4, #13, #17):
```
DEATH OF A USER: report that a guest/host died or became incapacitated during a reservation, OR user/3rd party witnessed
  death/incapacitation during a reservation.
INCAPACITATION: user is unconscious (e.g., coma) or unable to communicate or make decisions.
SEVERE INJURY: injury generally requiring overnight hospitalization. Examples: deep open wounds, dismemberment, crushing,
  multiple bone fractures, fractured spine/hip/pelvis, open/compound fractures or fractures requiring surgery,
  suffocation/poisoning causing loss of consciousness, brain bleeding/hemorrhaging, severe third/fourth-degree burns,
  internal organ damage, spinal cord injury, anaphylaxis/heat stroke/dehydration requiring hospitalization.
  TREAT ANY GUNSHOT WOUND AS A SEVERE INJURY.
MODERATE / NON-SEVERE INJURY: injury generally requiring treatment NOT involving an overnight hospital stay. Examples: minor cuts/scrapes,
  first/second-degree burns, sprains, bruises, dislocated shoulder, simple finger/toe fractures not requiring surgery,
  mild concussion without loss of consciousness, stitches with same-day release, black eye, mild-to-moderate allergic reaction, sunburn.
```
- Unconfirmed Fact to Check: whether emergency services/law enforcement are on scene; whether the reservation is currently active.

### #5 Drugs
- Contact reason: Drugs. Destination: Escalate to Safety, on both branches:
  - Drugs ONLY when the report references distribution, trafficking, production, or manufacture → Escalate to Safety.
  - Drugs for possession, cultivation, drug use or consumption, or offering drugs → Escalate to Safety.
- Captures: possession, use, cultivation, production, or distribution of Illicit Drugs (e.g., cocaine, heroin, meth, psilocybin, ayahuasca, peyote) or Cannabis (Marijuana >= 0.3% THC or Hemp < 0.3% THC) where prohibited by local law, house rules, or in common spaces; any drug activity in Designated Countries (Singapore, Malaysia, Indonesia, Korea); or drug paraphernalia left accessible.
- Excludes: cigarette/marijuana ODOR alone with no active drugs or paraphernalia found (Non-Safety: Messy or dirty listing); accidental exposure/poisoning causing injury (#13 Listing safety - Hazards with incident or injury).
- Severity tiers (§E, canonical):
```
Drugs: Illicit Drugs (non-cannabis drugs not prescribed by a medical professional, including entheogenic drugs: Heroin, Methamphetamine,
  Psilocybin, Ayahuasca, Peyote, Cocaine) and Cannabis (Marijuana >= 0.3% delta-9 THC and Hemp < 0.3% delta-9 THC).
PROHIBITED ACTS:
  Possession (identifiable drugs and/or Paraphernalia)
  Cultivation (growing Cannabis, Opium Poppy, Coca)
  Production (chemical synthesis or extraction)
  Distribution (shipping, receiving, packaging for profit/incentive)
  ... where Prohibited by Local Law (State Law in US), in ANY Common Space (shared kitchen, living room, hallway, laundry, pool),
  or ANYWHERE in Designated Countries (Singapore, Malaysia, Indonesia, Korea).
```
- Unconfirmed Fact to Check: whether identifiable drugs or paraphernalia are physically present or observed (not odor alone); whether the area is a shared common space.

### #6 Guest violation of listing access rules (Guest refuses to check out)
- Contact reason: Guest refuses to check out (S2/S3 name). Part 1 name: Guest violation of listing access rules. Destination: Escalate to Safety, non-urgent. ALWAYS NON-URGENT.
- Captures: guests overstaying checkout by 36 hours or more; guests explicitly refusing to vacate the property after checkout or cancellation; unauthorized occupants refusing to leave; guests accessing strictly prohibited/locked areas of a property (when not mapping to Physical privacy intrusions).
- Excludes: overstays under 36 hours with no refusal to leave (Non-Safety: Guest overstaying checkout); outside stranger forced entry (Break-in under #13).
- Non-Safety counterpart (S6, Resolutions): host reports of early or late check-in/checkout, keys missing or late, a guest who checked in an hour or more early, has not checked out by the agreed time, or has not returned keys within an hour of checkout → Resolutions, workflow Guest violation of listing access rules. Safety (#6) wins when its definition is met (W1).
- Severity tiers: none. Trigger = 36h+ overstay OR explicit refusal to vacate (SPLIT-OVR #4).
- Unconfirmed Fact to Check: exact number of hours past checkout; whether the guest has explicitly refused to leave.

### #7 Harassment and threats (Abusive behavior)
- Contact reason: Harassment and threats (Abusive behavior). Destination: Escalate to Safety (S2 name: "Harassment and insults"). Urgency: NOT automatically urgent.
- Captures: offensive, intimidating, demeaning, or malicious conduct NOT involving violent threats: targeted insults/profanity, slurs, contacting someone after being asked to stop (including via new accounts), doxxing/sharing PII publicly, contacting someone's workplace/family, sustained insulting messages (2+ days or high-volume bursts like 20+ messages in 4 hours), manipulated photos, knowingly false coercive claims, or refusing to return belongings until a demand is met.
- Excludes: direct or indirect threats of physical violence or property damage (#8); general frustration not directed at an individual; negative reviews or review disputes ("extortion" buzzwords without real blackmail/PII threats → Non-Safety: How Airbnb reviews work); legitimate threats of legal/regulatory action.
- Severity tiers (§F, canonical):
```
HARASSING BEHAVIOR: offensive, intimidating, or malicious conduct more severe than insults causing reasonable psychological/emotional
  harm: contacting after a clear no-contact request (including creating new accounts); doxxing/sharing PII or private messages
  publicly; contacting/threatening to contact workplace/friends/family (EXCLUDES asking for an Airbnb supervisor); sustained
  insulting messages over 2+ days or high-volume bursts (e.g., 20 messages in 4 hours); publishing manipulated photos to
  shame/harm; knowingly false claims to coerce action (false police/media/lawsuit threats to force cancellation; EXCLUDES false
  refund claims to CS); holding belongings hostage. EXCLUDES mutual heated arguments, prolonged CS frustration, legitimate
  legal threats, or negative reviews.
INSULTS AND DEMEANING CONDUCT: demeaning/belittling comments mocking intelligence, appearance, job, or personal traits
  ("moron," "ugly," "fat," "no wonder you work in a call centre") or targeted profanity ("F*ck you"). EXCLUDES general
  frustration ("This is f*cking ridiculous").
```
- Common misroutes: see SPLIT-HAR M1–M7 (Module 2.1 #13).
- Unconfirmed Fact to Check: exact words or conduct used (open-ended); whether PII was shared or no-contact boundaries were crossed; whether any physical or property threat was implied.

### #8 Harassment and threats (Violent threats & stalking)
- Contact reason: Harassment and threats (Violent threats & stalking). Destination: Escalate to Safety (S2 name: "Threatening behavior and stalking"). Urgency: ALWAYS URGENT.
- Captures:
  - DIRECT threats: credible/actionable explicit statements of intent to inflict pain, injury, or property damage, including threats with a weapon or threats to travel to an office/listing.
  - INDIRECT threats: implied harm ("watch your back," "I know where you live," or gun emojis during a dispute).
  - STALKING: following, monitoring, showing up uninvited at home/workplace, repeated unwanted contact/gifts causing fear for safety.
- Excludes: non-violating ill-will ("I hope karma gets you," "I hope you die"); conditional self-defense statements; clear exaggerations ("my parents will kill me"); accidental public crossing without monitoring intent.
- Severity tiers (§F, canonical):
```
DIRECT THREATS: explicit verbal or non-verbal statement of intent to inflict pain, injury, or property damage against the reporter or
  someone/something closely related (including threats while holding a weapon, sending a realistic gun photo during a dispute,
  threats to burn down a house, threats from a distance stating intent to travel/show up, or threats directed at CS/Airbnb offices).
  MUST be credible/actionable (face-to-face, immediate reporting/cutting off contact, or steps taken to carry out).
  If unactionable/distant with NO intent to travel, or reporter continued routine contact → treat as INDIRECT THREAT.
  Excludes clear exaggerations ("my parents will kill me").
INDIRECT THREATS: implicitly threatening communication without explicit harm statements ("You better let me in or else," "Remember,
  I know where you live," "It would be a shame if something happened to your family/property," "I'd watch my back," texting a gun
  emoji during a dispute). EXCLUDES conditional self-defense ("If you push me, I'll make you regret it") and wishing ill-will
  ("I hope you die," "Karma will catch up with you").
STALKING: subjecting someone to Harassing Behavior to the point of reasonable fear for safety: showing up at or monitoring
  home/workplace/known locations without consent; repeated unwanted calls/texts/social media contact (EXCLUDES repeated CS
  outreach); or unwanted gifts/letters/packages. EXCLUDES accidental public crossing or contact via law enforcement/legal counsel.
```
- Escalation rule: SPLIT-HAR and §4 apply. #8 wins over #7 when both are present.
- Unconfirmed Fact to Check: ask the caller to describe in their own words the exact words or actions used, and whether the threat was face-to-face or accompanied by intent to travel.

### #9 Hidden camera in a listing
- Contact reason: Hidden camera in a listing. Destination: Escalate to Safety.
- Captures: any camera or audio/video recording device intentionally disguised, concealed, or hidden inside everyday objects or structures (e.g., smoke detectors, clocks, air purifiers, outlets, vents, mirrors) anywhere inside or outside a listing.
- Excludes: visible/non-concealed indoor cameras or undisclosed exterior cameras (#20); disclosed exterior cameras in general outdoor areas (Non-Safety: Permitted).
- Precedence: beats #20 (W2: hidden camera beats an undisclosed security camera). Hidden camera + listing that materially differs from its photos → #9 wins; the misrepresentation is a separate Trust matter (P3).
- Severity tiers: no separate tiers. Camera rules: SPLIT-CAM (Module 2.1 #8) and §L (#20).
- Unconfirmed Fact to Check: whether the device is physically hidden/disguised inside another object versus visibly mounted; its exact location.

### #10 Hosting safety for services and experiences
- Contact reason: Hosting safety for services and experiences. Destination: Escalate to Safety.
- Captures: safety incidents, injuries, unsafe equipment, unvetted/high-risk activities, or policy violations occurring during an Airbnb Experience or Service reservation.
- Excludes: standard home stay listing hazards (#13).
- Severity tiers: none stated in source. Urgency: every Service or Experience reservation is URGENT (3.4).
- Unconfirmed Fact to Check: whether the incident occurred during an Experience or Service booking; whether any participant sustained an injury.
- Note: #10 is NOT in the §2 tier list. Apply W4 tie rules (Conflict C-08).

### #11 Intimate partner violence
- Contact reason: Intimate partner violence (S2: "Intimate partner violence (Domestic violence)"). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: physical violence, sexual violence (including reproductive coercion), stalking, or threats of physical violence (including rampaging, throwing objects, or hitting/kicking walls during an argument) committed by or against an Intimate Partner in connection with an Airbnb reservation; AND a Survivor continuing to travel/host with an Abuser after prior warning.
- Excludes: violence or threats between non-intimate partners (strangers, neighbors, or standard host/guest disputes) → #17 or #8.
- Severity tiers (§G, canonical):
```
INTIMATE PARTNER VIOLENCE: abuse or aggression used on one's Intimate Partner, including physical or sexual acts of violence or verbal threats of violence.
IPV PHYSICAL VIOLENCE: hitting, kicking, biting, slapping, pulling, punching, choking, beating, scratching, pinching, hair-pulling, stabbing,
  shooting, drowning, burning, hitting with an object (including non-consensual "rough play"), forcible physical restraint (locking/blocking
  in a room, holding down), forcing drug/alcohol use, or threat with a weapon.
IPV SEXUAL VIOLENCE: any unwanted physical, verbal, or non-verbal sexual act without express consent or by force/coercion, including
  reproductive coercion (preventing contraception, forcing pregnancy or abortion).
IPV STALKING: monitoring/showing up at an Intimate Partner's home/workplace/known locations, repeated unwanted contact, or unwanted
  gifts/packages causing fear for safety.
SURVIVOR CONTINUED TO TRAVEL OR HOST WITH ABUSER: second report of IPV involving the same Survivor and Abuser AFTER previously asking the
  Survivor not to travel/host together. (If the Accused shows up WITHOUT the Survivor's consent, it is NOT a violation by the Survivor.)
THREATS OF PHYSICAL VIOLENCE (IPV): threatening to hurt/kill an Intimate Partner, children, family, or pets, or Rampaging (throwing objects,
  hitting/kicking walls, doors, or inanimate objects during an argument).
```
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint and do NOT ask investigative questions (PG-3).

### #12 Listing safety - Gas leaks
- Contact reason: Listing safety - Gas leaks. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: active gas leaks, strong smell of gas, sounding carbon monoxide (CO) alarms, or faulty gas appliances (stove, boiler, water heater) leaking gas or fumes during an active OR inactive reservation (UNLESS guest-caused or disproven).
- Excludes: listings smelling musty, "funny," or smelling like cigarette/marijuana smoke (Non-Safety: Messy or dirty listing); gas stove/igniter failing to light with NO gas smell or leak (Non-Safety: Broken or missing amenities).
- Severity tiers: a reported or suspected gas leak is a SEVERE HAZARD (Q2 gas leak table, Module 2.4). Not a violation if proven false, caused by guest negligence (e.g., the guest leaving the stove on), or if professional documentation confirms no leak.
- Unconfirmed Fact to Check: whether there is an active smell of gas or a CO alarm sounding.

### #13 Listing safety - Hazards with incident or injury
- Contact reason: Listing safety - Hazards with incident or injury (S2: "Other listing safety concern"). Destination: Escalate to Safety.
- Captures: listing, amenity, or common-space safety hazards (structural collapse, high falls >30", drowning, electrical shock, fire, toxic fumes/pesticides, contaminated water, widespread black mold, faulty furniture/shattered glass, or outside stranger break-ins) that resulted in an actual incident, exposure, or physical injury.
- Excludes: proactive reports of UNINJURED Moderate or Severe Hazards (non-incident; see SPLIT-HAZ #6 and Part 2 Category 6); severe injury/death on an inactive/completed reservation (Part 2 Category 6, Historical Injury / Property Damage Claims); defective door/window locks, unsecured safes, or standard broken appliances with NO break-in or injury (Non-Safety: Broken or missing amenities).
- Severity tiers (§H and Q2, canonical hazard guide):
```
BREAK-IN: purposeful unauthorized entry or attempted entry from outside into the listing by someone not associated with the reservation
  or listing (even if nothing is taken; host collusion = account removal). EXCLUDES entry/accidental intrusion by authorized persons
  (cleaner, property manager, prior guest with keys/codes); neighbor entry without theft (→ Physical privacy intrusions #16);
  break-ins facilitated by guest negligence (leaving door unlocked).

INHERENT HAZARDS: high fall hazards (>30 inches / 76.2 cm: unfenced cliff, balcony without railing, stairs without banisters) and
  drowning hazards (accessible pools, ponds, rivers, lakes). Pools missing drain covers = suspend until installed & disclosed;
  balconies/stairs without railings/banisters must be structurally stable and disclosed; broken railings/banisters or 2nd-floor wall
  holes must be fixed (no disclosure needed once fixed). Properly maintained and disclosed inherent hazards resulting in injury/drowning
  without malfunction are NON-VIOLATING.

8-CATEGORY HAZARD COMPARISON GUIDE:
  1. Structural
     - Severe: visibly cracked/broken/rotting roof rafters or support beams; severe roof sagging and water damage; ceiling with large
       cracks and falling plaster; large hole in 2nd-floor floor; deteriorated deck with rotting floorboards.
     - Moderate: uneven pavement with slip risk; countertop or tiles with chipped sharp edges creating a scrape/cut hazard.
     - Non-Violating: peeling paint; small superficial ceiling cracks; visible dry water stains without active leak; slightly uneven
       flooring/minor squeaks; small chips/cracks in tiles or countertops.
  2. Fire & Electrical
     - Severe: paper/cardboard/fabrics stacked against space heater or radiator; solvents/aerosols stored directly above a gas stove;
       outdated, unplugged, or faulty smoke/CO alarm or fire extinguisher; extension cords used as permanent wiring; broken electric
       fence causing electrocution.
     - Non-Violating: properly stored firewood; cleaners stored away from heat; smoke detector with low battery warning but still
       functional; normal temporary use of extension cords/power strips without overloading; non-functioning electric fence.
  3. Toxic Poisoning & Fumes
     - Severe: heavy indoor pesticide spraying without proper ventilation; pesticide powder applied along floors/counters; unlabeled
       pesticide containers left behind by host/exterminator; inability to ventilate an area with pervasive paint or chemical fumes.
     - Moderate: short exposure to paint or bleach fumes.
     - Non-Violating: evidence of professional pest control with proper ventilation/cleanup; standard household cleaners stored under
       sink in sealed containers; smell of paint/cleaning supplies with ability to ventilate by opening windows.
  4. Contamination & Mold
     - Severe: well water confirmed contaminated with E. coli/fecal bacteria or floodwater entering water system; sewage backing up into
       sinks/showers/tubs or methane gas backing up through drains; hot tubs/spas with poor sanitation, filtration, or unsafe temperatures;
       large areas of black mold covering walls/ceilings/HVAC outside normal bathroom areas (or linked to illness).
     - Non-Violating: tap water with slight cloudiness/discoloration/odor without confirmed contamination; toilet that occasionally runs/needs
       double flushing; slow drain with gurgling; pool/hot tub with slightly cloudy water but proper chemical balance and maintenance records;
       shower mildew cleanable with household products; musty basement smell from humidity without significant mold.
  5. Crushing Hazards
     - Severe: teetering or visibly leaning bookshelf/wardrobe not attached to wall; improperly secured overhead shelving.
     - Non-Violating: sturdy four-legged unattached furniture; slightly loose small decorative shelf or cabinet doors without fall risk;
       wall-attached tall bookshelf or wall-mounted TV that wobbles slightly.
  6. Utility & Appliance
     - Severe: gas boiler with expired/out-of-date service sticker; gas stove/oven leaking gas; fireplace/wood stove with blocked chimney
       causing indoor smoke/fumes; gas water heater installed without proper exhaust ventilation; electrocution from shower head; damaged
       bathroom outlet near water sources.
     - Non-Violating: appliances with up-to-date service records and minor cosmetic wear; water heater near but not past replacement date;
       dishwasher not draining properly; loud refrigerator; poorly functioning electric stove or stove not igniting properly with NO gas
       leak; fireplace with minor soot buildup and clear airflow; properly functioning bathroom outlets.
  7. Fall, Trip & Slip
     - Severe: wobbly or deteriorating railing on outdoor staircase; staircase with missing or broken steps >30" from floor; unsecured rug on
       slippery hardwood at top of stairs.
     - Moderate: uneven pavement, cracked walkways, or lifted paving stones in driveway/entrance path; slippery bathroom floor/shower/tub due
       to lack of bath mat/anti-slip surface; unsecured rug on slippery hardwood in high-traffic area.
     - Non-Violating: well-maintained walkways with minor cosmetic cracks; winter weather slip conditions where preventative requirements were
       met; bathroom slip/fall with no faulty objects; stair slip where appropriate handrail exists and stairs have no defects; carpeted
       staircase; slightly wrinkled but secured rug.
  8. Faulty Furniture & Glass
     - Severe: pressure cooker with faulty seal creating explosion risk; folding or Murphy bed with broken locking mechanism.
     - Moderate: cookware with loose handles creating burn risk; folding table with faulty locking mechanism; furniture/wall with exposed
       sharp jagged cut edges; shattered glass shower/tub door; large glass door/window with visible cracks that could shatter; broken glass
       on floor/countertop.
     - Non-Violating: pots/pans with minor scratches; folding chair that locks securely; rounded/covered furniture corners; intact glass
       fixtures with minor scratches; normal furniture wear.

Q2 Severe rule applies to all eight categories: a risk that could reasonably result in Severe Injury or death is Severe even if the
  reported outcome is Moderate. Full Q2 detail: Module 2.4.
```
- Unconfirmed Fact to Check: whether anyone suffered an actual physical injury, exposure, or break-in; whether the reservation is currently active.

### #14 Missing person
- Contact reason: Missing person. Destination: Escalate to Safety.
- Captures: reports that a guest, host, or co-traveler has disappeared or cannot be located under concerning circumstances, or welfare checks involving law enforcement or family/emergency contacts.
- Excludes: standard check-in communication delays or unresponsive host/guest (Non-Safety: Can't reach host/guest).
- Severity tiers: none stated in source.
- Boundary (SPLIT-REP #5): unresponsive at check-in or communication delay → Non-Safety; true disappearance, welfare concern, or law enforcement involvement → #14.
- Unconfirmed Fact to Check: how long the person has been unreachable; when and where they were last seen; whether law enforcement has been contacted.

### #15 Neglect and endangerment
- Contact reason: Neglect and endangerment. Destination: Escalate to Safety.
- Captures: a Caregiver leaving a Child (<18), Vulnerable Adult, or animal without appropriate care/supervision, or exposing them to clear danger in connection with a reservation (e.g., unattended child/animal in a hot car, accessible firearms/chemicals/medications, drunk driving with a minor, abandonment, withholding urgent medical care, animal hoarding, or caregiver kidnapping).
- Excludes: brief one-time accidents with immediate corrective action; non-abusive supervision (e.g., 6-year-old inside watching TV while caregiver is by the pool; teen unsupervised overnight); active physical assault (#17).
- Severity tiers (§I and Q5, canonical; Q5 definitions and worked examples in Module 2.4):
```
CORE: Caregiver leaves a Child (<18), Vulnerable Adult, or animal without appropriate care/supervision or exposes them to dangerous conditions.
CRITICAL ESCALATION DEFINITIONS: Kidnapping of a Child or Vulnerable Adult; Child Sexual Abuse Material (CSAM → #24).
ACCIDENTS VS NEGLECT: brief one-time mistake with immediate corrective action (running inside for lockbox code, realizing car window is
  up, immediately returning for dog) = non-violating Accident. Leaving a Vulnerable Individual or animal exposed to clear danger without
  supervision = Neglect/Endangerment. Default to Moderate Neglect if Severe is unclear.

SEVERE — ENDANGERMENT (Account Removal):
  Violating: drunk driving with a Vulnerable Individual aboard; pointing a firearm at a Vulnerable Individual "as a joke"; leaving hazardous
    substances, medications, firearms, or chemicals within a Child's reach; animal fighting.
  Non-Violating: smoking a cigarette near a Child; dog left briefly in a temperature-controlled vehicle during a short errand.
SEVERE — SEVERE NEGLECT (Account Removal):
  Violating: leaving an infant/toddler unattended in a hot car; leaving an animal in a hot car needing medical assistance; abandonment
    with no clear plan to return; withholding urgent medical attention (epi-pen, insulin) resulting in Severe Injury; hypothermia/heat
    stroke from exposure without clothing/shade/water; failing to treat an obviously broken bone; animal hoarding (overcrowded/unsanitary).
  Non-Violating: leaving a 6-year-old inside watching TV for an hour while Caregiver is outside by the pool; leaving a 9-year-old alone
    for 2 hours asleep at night; Caregiver briefly crossing street for a ball while 1- and 2-year-olds are in a gated indoor area.
MODERATE — MODERATE NEGLECT (Final Warning):
  Violating: leaving a 10-year-old unsupervised overnight (7:00 PM–7:00 AM); leaving an animal unattended in a hot car (no medical
    assistance needed); leaving a dog alone for a day without water; failing to administer non-emergency medication for an extended period;
    relying on host for extended childcare without consent.
  Non-Violating: leaving a teen unsupervised overnight (7:00 PM–7:00 AM).
```
- Unconfirmed Fact to Check: age/vulnerability of the individual or animal; duration and conditions of exposure; whether the reservation is currently active.

### #16 Physical privacy intrusions
- Contact reason: Physical privacy intrusions (S2 name: "Physical privacy intrusions (Privacy violation)"). Destination: Escalate to Safety. NOT a disengage reason (ESC-6).
- Captures: unpermitted entry into any Non-Shared Space (occupied or unoccupied bedroom, bathroom, entire-home stay) or unauthorized access to Personal Items by an affiliated or known party (host, co-host, cleaner, property manager, neighbor, or mistaken overlapping guest), as well as peeping/spying into private spaces or two-way mirrors.
- Excludes: forced/attempted unauthorized entry from outside by an unassociated stranger (Break-in under #13); presence in shared common spaces; post-checkout entry after reservation end; legitimate emergency intervention; prior documented consent; or host arrival within 1 hour of check-in for innocent greeting/prep.
- Severity tiers (§J, canonical; definitions in Module 2.4 Q3):
```
SEVERE (Account Removal / Permanent Listing Removal for Pro Hosts): forcing open a bedroom door; picking a bathroom lock; entering a
  bathroom while someone is showering; deliberately spying through a closed bedroom window; picking a lock to access financial records/medication;
  unlocking a user's phone; installing peepholes/two-way mirrors.
MODERATE (1st: Final Warning & Educate | 2nd: Account Removal): intruding without respect for privacy even with a believed legitimate reason
  (Host enters guest's room in rooms listing to check cleanliness; Host brings property agent to view active entire-place stay; guest knocks
  and enters Host's bedroom without permission; unintentionally entering a private room while someone is naked/engaged in sexual act; Host going
  through pockets of guest's laundry; guest entering off-limits basement to look at stored items).
MINOR (1st–3rd: Warn & Educate | 4th: Chronic Review): innocent or unintentional intrusion (Host enters entire place believing guests haven't
  checked in yet; cleaner enters before checkout believing guests left; Host mowing lawn incidentally sees guest changing; guest in shared
  listing enters occupied bathroom unaware; Host mistakenly gives same door code to two guests or allows overlapping early check-in;
  Host arrives within 1 hour after check-in to greet guest, show property, or finish prep).
NO VIOLATION EXCLUSIONS: shared common spaces; Host entering entire-place listing after reservation end (even if guests overstayed);
  legitimate emergency intervention (fire, medical emergency, active party) or law enforcement access; documented prior consent;
  briefly glancing/overhearing while walking past an open door.
```
- Unconfirmed Fact to Check: whether the space was a private non-shared area or shared common space; who entered; whether prior consent or an emergency existed.

### #17 Physical violence
- Contact reason: Physical violence (Contact Reason: Physical assault). Destination: Escalate to Safety. Urgency: active → URGENT; inactive → NON-URGENT; EIP → urgent by condition.
- Captures: inflicting or attempting to inflict physical harm on another person or animal, or using physical body posture to instill reasonable fear of harm (physical intimidation, e.g., blocking an exit with one's body), including both contact and non-contact attempts. Takes priority over Community Disturbances when occurring during a party. For any Weapon discharge or firearm event, AIM is the test (SPLIT-GUN Step A). Discharged without being aimed at a Person, animal, or listing is NOT this reason → Community disturbance #2.
- Excludes: reasonable self-defense against imminent harm (Q4 three-part test); incidental reflexive physical contact; non-abusive minor parental child discipline; Intimate Partner Violence (#11).
- Core rule: Physical violence requires harm or threatened harm to a person or animal. Property damage is a money concern (W-RULE pattern P5).
- Severity tiers (§K, canonical; definitions in Module 2.4 Q4):
```
SEVERE (Account Removal): physical contact or aggravated Attempt (with or without a weapon) causing or reasonably likely to cause
  Substantial Physical Pain or Severe Injury.
MODERATE (1st: Final Warning | 2nd: Account Removal): physical contact or Attempt causing or reasonably likely to cause Minimal Physical Harm.
MINOR (1st: Warn & Educate | 2nd: Final Warning | 3rd: Account Removal): Physical Acts of Intimidation, no physical contact occurs, but
  physical behavior creates reasonable fear of harm (e.g., blocking an exit with body).
NO VIOLATION EXCLUSIONS: reasonable self-defense against imminent harm; incidental/reflexive reactive contact; non-abusive minor parental
  child discipline; Standard of Proof not met.
```
- Unconfirmed Fact to Check: whether anyone sustained a physical injury; whether the reservation is active; open-ended description request if a broad label was used (PG-7).

### #18 Restricted & prohibited listings or services
- Contact reason: Restricted & prohibited listings or services (S2 names: "Restricted and prohibited listings"; "Restricted and prohibited service or experience"). Destination: Escalate to Safety.
- Captures: listings or services offering illegal activities, prohibited dangerous goods, or restricted commercial operations violating Airbnb's Prohibited Listings/Services policy. Note: weapon-specific reports classify as #19.
- Excludes: standard amenity or listing inaccuracy complaints (Non-Safety).
- Urgency: #18 listings ALWAYS NON-URGENT (homes variant only). Service or experience variant URGENT (3.6).
- Non-Safety counterparts: reporting a listing that violates Airbnb's standards (restricted and prohibited listings) → Trust, UNLESS a safety risk is inside the report (user harm, sexual assault → Safety). Restricted and prohibited listings where Airbnb must restrict because of local law or legal risk → RR (S9.7).
- Severity tiers: none stated.
- Unconfirmed Fact to Check: specific prohibited activity or item offered at the listing/service.

### #19 Weapon(s) reported
- Contact reason: Weapon(s) reported (S2: "Weapon(s) reported, weapons and dangerous objects"). Destination: Escalate to Safety.
- Captures: undisclosed, unsecured, or unlawfully possessed Firearms at a listing; firearms in listings accommodating more than one booking at a time; or improperly/unsafely stored Ammunition, Dangerous Objects (bow and arrow, fireworks, axe), or Non-Lethal Self-Defense Devices (pepper spray).
- Excludes: disclosed and properly Secured (host) or Safely Stored (guest) weapons in an Entire home or single-booking Room listing (permitted); weapon assault, or a firearm aimed at or fired at a Person, animal, or listing (#17 / EIP); a weapon discharged but not aimed at a Person, animal, or listing (Community disturbance, #2 Reporting a party or event); a threat with a weapon and no attempt at physical violence (#8).
- NOTE: a host or guest who discharges a firearm at or near the listing does NOT hold a safely stored or secured firearm, so the storage defense is gone.
- Severity tiers (§O and Q1, canonical; definitions in Module 2.4 Q1):
```
CORE POLICY:
  Firearms: prohibited at listings UNLESS possession complies with applicable laws, Firearms are clearly disclosed, Safely Stored (guest) or
    Secured (host), and the listing accommodates only one booking at a time.
  Ammunition & Dangerous Objects (including bow and arrow, fireworks, or an axe): permitted as long as Safely Stored in a reasonably safe manner.
    Unsecured/improperly stored fireworks → Weapon(s) reported; setting off fireworks disturbing neighbors → Community disturbance
    Excessive Noise; fireworks causing fire/injury → Listing safety #13 / EIP.
  Non-Lethal Self-Defense Devices (including pepper spray): permitted as long as safely stored in a reasonably safe manner.
PERMITTED vs VIOLATING:
  Permitted (Non-Safety): Secured weapon (host) or safely stored weapon (guest) that is disclosed in an Entire home or Room listing
    accommodating at most one booking at a time.
  Violating (Safety): undisclosed, unsecured, or unlawfully possessed firearms; firearms in multi-booking listings; improperly stored
    dangerous objects/ammunition; or active weapon threats/use.
```
- Unconfirmed Fact to Check: type of weapon/object; whether it was disclosed before booking; how/where it is stored; whether the listing accommodates only one booking at a time.

### #20 Security camera or recording device in listing
- Contact reason: Security camera or recording device in listing (S2: "Security camera or recording device NOT in a private space" OR "...in a private space such as a bedroom or bathroom"). Destination: Escalate to Safety (both rows).
- Captures: any visible/non-concealed security camera or recording device located inside a listing (except Japan Hotel Business License indoor entryway exception); exterior cameras NOT disclosed prior to booking; cameras monitoring private outdoor spaces (outdoor shower, fenced hot tub) or interior spaces; undisclosed common-area noise decibel monitors or monitors in private spaces; or non-consensual public sharing of recordings.
- Excludes: disclosed exterior cameras in general outdoor spaces or disclosed common-area noise decibel monitors (Non-Safety: Permitted); intentionally disguised/concealed devices (#9).
- Severity tiers (§L, canonical):
```
CONTACT REASONS: Security camera or recording device in listing AND Hidden camera in a listing.
PERMITTED DEVICES (Non-Safety): disclosed outdoor security cameras in general outdoor spaces; disclosed Noise Decibel Monitors in common
  areas; Smart Home Devices; unused/packaged devices; Japan Hotel Business License indoor entryway camera (disclosed); non-recording motion detectors.
PROHIBITED DEVICES (Safety): hidden or indoor security cameras/recording devices (except Japan entryway); exterior cameras NOT disclosed prior
  to booking; cameras monitoring Private Outdoor Spaces (outdoor shower, fenced hot tub) or interior spaces; undisclosed common-area noise
  decibel monitors or any monitor in a private space; non-consensual public sharing of recordings; uncertainty about disclosure timing or
  recording capability; APAC user reporting any undisclosed camera REGARDLESS of reservation status.
```
- Camera disclosure gate and Japan exception: SPLIT-CAM (Module 2.1 #8).
- Unconfirmed Fact to Check: exact placement (indoor vs outdoor, private vs common area); whether it was disclosed prior to booking; whether it can record or transmit audio or video.

### #21 Sex work
- Contact reason: Sex work. Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: provision of sex acts in exchange for money or goods (Sex Work and Solicitation, including Sex Tourism, and guests bringing or attempting to bring a sex worker to a listing, or hosts facilitating); Commercial Pornography production; or Commercial Sex-Related Activities within listings or Services/Experiences globally.
- Excludes: a sex worker using Airbnb solely for normal accommodation without conducting sex work activities; any indication of minors (<18), CSAM, or human/sex trafficking (#24).
- Severity tiers (§M, canonical; definitions in Module 2.4 Q6):
```
CORE: provision of sex acts in exchange for money or goods within listings or Services/Experiences globally (even where legal), including
  Sex Work and Solicitation (Sex Tourism, bringing/attempting to bring a sex worker to a listing, or host facilitating), Commercial Pornography,
  and Commercial Sex-Related Activities.
ESCALATING: any CSAM, Sex Trafficking/Exploitation, Pimping, Pandering, Procuring, Forced/Child Labor, Child Sexual Exploitation, or Human
  Smuggling maps to #24 Trafficking or exploitation.
SOP SIGNALS:
  PRIMARY (meets SOP → Account Removal for Sex Work/Commercial Pornography; 1st Violation Final Warning + Cure & Confirm for Solicitation):
    law enforcement report; accused admission visible to Airbnb; on-platform violation or photo/audio/video recording; credible report of
    solicitation or bringing/facilitating sex worker at listing.
  SECONDARY: 3+ unauthorized guests witnessed; verified active sex ad for same time/location.
  SUPPORTIVE EVIDENCE (3+ signals): 3+ items of sex paraphernalia (condoms/wrappers, sex toys, lubricant); dirty linens/bodily fluid stains;
    cash transaction signs; repeated noise complaints; inconsistent backstory/ID; third-party check-in; privacy rearrangement; or prior Sex Work
    case note/strike.
NON-VIOLATION: sex worker using Airbnb solely for normal travel/accommodation and NOT for sex work activities.
```
- Unconfirmed Fact to Check: whether sexual services or commercial pornography are actively occurring or solicited at the listing; whether any minor (<18) or coercion/trafficking indicators are present.

### #22 Sexual assault and misconduct
- Contact reason: Sexual misconduct (Part 1 name: Sexual assault and misconduct). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- Captures: any unwanted sexual contact or sexual behavior committed without express consent, or by force, intimidation, manipulation, or coercion, as well as Intentional Indecent Observation.
- Excludes: consensual adult interactions; Intimate Partner Sexual Violence (#11).
- Severity tiers (§N, canonical):
```
CORE: unwanted sexual contact or behavior committed without express consent, or by force, intimidation, manipulation, or coercion,
  plus Intentional Indecent Observation.
SURVIVOR-CENTRIC AND ACCUSED NO-CONTACT RULES:
  - Never question, challenge, or interrogate a Survivor, and never ask for unnecessary or already-provided details.
  - Never contact the accused if the reported violation is Sexual Violence or Intentional Indecent Observation.
  - User platform history (tenure, ratings) must never be used to discredit a report.
```
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint and NEVER question, challenge, or interrogate a Survivor (PG-3, PG-4).

### #23 Suicide or self-harm
- Contact reason: Suicide and self-harm (S2 name). Destination: Escalate to Safety. Urgency: ALWAYS URGENT.
- CALL HANDLING (the ONLY reason with a disengage rule): Do not warm, only disengage. Never warm transfer a Suicide or self-harm call. Do not keep the caller on the line and do not hand the call to anyone. Disengage the call, then escalate in writing as "Escalate to Safety". This disengage rule belongs to Suicide and self-harm ONLY. Do NOT copy it to Privacy violation or to any other reason.
- Captures: any explicit or implied threat, expression of intent, or active attempt of suicide or self-harm by a guest, host, or co-traveler in connection with an Airbnb reservation or support interaction.
- Excludes: hyperbolic idioms ("my parents are going to kill me") or wishing ill-will on someone else (#7/#8).
- Severity tiers: none stated.
- Unconfirmed Fact to Check: current physical location/reservation status ONLY if needed for emergency dispatch; do NOT interrogate the caller (PG-6).

### #24 Trafficking or exploitation
- Contact reason: Trafficking or exploitation. Destination: Escalate to Safety. Urgency: ALWAYS URGENT. Do not close as a duplicate.
- Captures: Human Trafficking (including Forced Labor and Sex Trafficking), Pimping, Pandering, or Procuring, Child Labor, Child Sexual Exploitation, Human Smuggling, and Child Sexual Abuse Material (CSAM) in connection with an Airbnb reservation or user.
- Excludes: consensual adult sex work without trafficking/exploitation indicators (#21).
- Severity tiers: Q6 (Module 2.4), including the Child definition, all definitions, all primary and secondary signals, and hotspot geographies (note only, not a rule by themselves).
- Trust counterpart: "Child exploitation imagery review" is a Trust contact reason. Never download, store, or distribute the content, never request visual confirmation, and do not transfer the reporter's case (S4). See Conflict C-27.
- Unconfirmed Fact to Check: none on frontline triage. Apply strict trauma-informed restraint; do NOT ask proactive questions to determine a survivor's identity if not provided; NEVER request, share, download, or screenshot CSAM (PG-5).


---


---

## PART 4 — NON-SAFETY AND ON-TRIP (verbatim from V22 Module 5; per-reason reorganization pending)

## MODULE 5: NON-SAFETY & ON-TRIP ENGINE (Sections R & S, plus Part 2)

Reached only when Gates 0, 1, and 2 did not produce a winning Safety or RR concern (Module 1, G3).

### 5.1 Part 2: The Seven Non-Safety Categories (G3 detail)

```
CATEGORY 1  On-Trip & Listing Issues (Guest)
  - Broken or missing amenities: defective door/window/sliding-door locks, unsecured safes, broken AC/heating, non-draining dishwasher,
    broken TV/washer/dryer, stove not igniting without gas leak, minor cosmetic wear, or intact scratched glass with no physical injury or break-in.
  - Messy or dirty listing: unclean rooms, dirty linens, musty/cigarette/marijuana odors alone, or cleanable shower mildew.
  - Pests in listing: bed bugs, ants, roaches, or rodents with no physical bite/injury.
  - Listing not as described: missing advertised features, inaccurate photos, or layout discrepancies.
  - Can't reach host/guest: unresponsive party during check-in or trip coordination WITHOUT missing-person welfare flags.
  - Guest overstaying checkout: overstay under 36 hours with no refusal to leave.
  - Noise or neighborhood disturbance: a neighborhood disturbance unrelated to a party, event, or gathering, including ambient city,
    traffic, or construction noise. If the disturbance is tied to a party, event, or gathering, OR a guest is being complained about,
    this is NOT the answer; that is Part 1 Safety (Reporting a party or event, or Neighbor complaint).

CATEGORY 2  Problems with Guests (Host)
  - Host damage protection / AirCover: guest-caused property damage, stained linens, or extra cleaning fees (when no active safety
    incident requires immediate Safety priority first).
  - House rules violation: bringing unauthorized pets, indoor smoking reported ONLY by host, or minor rule breaches without community disturbance.

CATEGORY 3  Booking, Paying & Resolution Center
  - Resolution Center money requests: sending or disputing reimbursement requests for damages, extra guests, or agreed services.
  - Payment & pricing inquiries: questions about charges, security deposits, currency conversion, or coupons.

CATEGORY 4  Cancellations, Refunds & Payment Methods
  - "I'm uncomfortable with this reservation": guest wants to cancel/refund due to unexpected shared living spaces, disclosed exterior
    cameras, or general discomfort WITHOUT a policy violation. (Not for a physical defect; see 5.9.)
  - Guest/Host cancellation & refund requests: standard policy cancellations, extenuating circumstances, or rebooking assistance.

CATEGORY 5  Managing Listings, Taxes & Host Payouts
  - When you'll get paid: delayed host payouts, payout method setup, or hotel partner payment inquiries.
  - Listing management & calendar settings: updating house rules, disclosures, pricing, or availability.

CATEGORY 6  Community Standards, Safety Disputes & Internal Admin
  - Uninjured Listing Safety Hazards / Prohibited Content: proactive reports of uninjured Moderate or Severe listing safety hazards
    (no harm reported), or User-Generated Content violating Content Policy.
  - Historical Injury / Property Damage Claims: bodily injury medical reimbursement, guest property theft/damage, or severe injury/death
    on an inactive/completed reservation.
  - Resource Abuse: suspected false or retaliatory reports made to manipulate refunds or outcomes.

CATEGORY 7  Your Account and Reviews
  - Appeal account suspension: follow-ups or appeals from Safety-suspended users (Safety Ghosting; see 1.1 and Conflict C-05).
  - How Airbnb reviews work: disputes over negative reviews, review removal requests, fake bookings/fake reviews, or "extortion"
    buzzwords tied to ratings without real threats/blackmail.
  - Account access & security: compromised account recovery, password resets, or unauthorized profile changes.
```

### 5.2 Part 2 Ordering Note

```
- Within Non-Safety, the winning reason is decided by W3 and W4 (Module 1.6), NOT by category number.
- Host damage protection applies only when no active safety incident requires Safety priority first (Category 2 rule).
- Service-level boundary: a guest describing a noise or defect that spoiled the stay is still Non-Safety unless the caption shows
  a Part 1 trigger (see 5.15).
```

### 5.3 The 14 On Trip Contact Reasons (use these EXACT names, §R2)

| # | Exact On Trip contact reason |
|---|---|
| 1 | Host failed to provide promised refund |
| 2 | Listing doesn't match online description |
| 3 | Mold or other allergens in listing |
| 4 | Broken or missing amenities |
| 5 | Pests in listing |
| 6 | Smoke or other odors in listing |
| 7 | Messy or dirty listing |
| 8 | Reporting noise or construction |
| 9 | Disputing a violation of the ground rules for Hosts |
| 10 | Reporting a payment scam |
| 11 | Home host is late or unresponsive at check-in time |
| 12 | Host isn't responding to messages |
| 13 | Listing isn't ready for check-in |
| 14 | You don't know how to check in |

Source wording in §S6 (Resolutions list): "Pests in listing including bed bugs", "Home host is late or unresponsive at check-in time", "Host isn't responding to messages", "You don't know how to check in". Apply the §R2 names above as the exact contact reasons.

Bait and switch is NOT On Trip: the guest was moved to or offered a different place than advertised, or the host asks for extra payment to use listed amenities or advertised space → TRUST (see 5.14 and 5.16).

### 5.4 On Trip Scope (§R1, canonical)

```
PURPOSE: assist GUESTS reporting a cleanliness, accuracy, check-in, or communication issue that violates the Ground Rules for Host policy for homes.

GUEST-REPORTED ONLY. When a HOST reports a broken amenity, an unready listing, a cleanliness problem, or any similar issue about
  their own listing or booking → do NOT file here. A host report goes to Resolutions. A host who needs to cancel goes to Resolutions (see Conflict C-04).
  Reporter decides the path, not the subject matter.

EXCEPTION (bed bugs/pests relayed by host): when a Host relays a Guest's report of bed bugs or pests, open a Resolutions case for the
  Host's listing issue AND a Resolutions On Trip — Pests in listing case for the affected Guest.

AIRCOVER FOR GUESTS: applies when the guest reports the issue WITHIN 72 HOURS OF DISCOVERY to Airbnb, the host, or through the Resolution Center.
  The 72-hour window does NOT apply to unmet financial commitments.

COVERS: cleanliness issues; accuracy and amenity issues; check-in issues under Check-in and listing access issues; communication issues;
  host late or unresponsive; rebooking when the guest has an on-trip issue; bed bugs; and unmet financial commitments.

DOES NOT COVER: listing accessibility features; a host asking a guest to cancel a homes reservation; security cameras and recording devices;
  guest issues with services and experiences; major disruptive event cancellations.
```

### 5.5 Ground Rules for Homes: The Four Pillars (§R3)

```
CLEANLINESS: the host ensures the listing is clean and free of health hazards, such as mold, before check-in.
ACCURACY: listing pages must be accurate, including any use of AI or other digital technology to augment or edit a listing.
COMMUNICATION: hosts and co-hosts respond to guest inquiries before and during stays, and honor promises to refund or compensate in a timely manner.
ACCESS: hosts provide consistent access to the listing for the duration of the stay.
```

### 5.6 Violation Taxonomy and Severity (§R4, drives the refund band)

```
HIGH SEVERITY (generally 30 percent of impacted nights from the host):
  Cleanliness: high risk mold, bodily fluids, dirty linens, trash around the listing, unswept floors or unvacuumed carpets,
    significant amount of pet hair, noticeable smell, messy kitchen, dirty bathroom, personal belongings or excessive clutter.
  Pests: high health risk pest, infestations.
  Accuracy: listing type or privacy not as advertised, unexpected people present, inaccurate location, undisclosed house rules or
    material change to house rules, unconfirmed reservation change, occupancy misclassification.
  Amenities: missing critical amenity, including lock on bedroom door, critical amenities for children, gym, pool, hot tub, wifi as
    advertised, kitchen appliances, washer and dryer, TV, dedicated workspace, air conditioning, heating, safety feature, home safety
    amenities, towels and bed linens, free parking, EV charging, other critical amenity.
  Function and access: amenity not working as expected, unexpected access restrictions, unexpected noise, major aesthetic discrepancy,
    unexpected amenity issue, trouble with lock, unresponsive host, hard to locate, unclear instructions.

LOW SEVERITY (generally 10 percent of impacted nights):
  Had to wait, hard to get inside, trash left behind in trash barrels, dirty appliance, house essentials, dishes and silverware,
  cooking basics, other additional amenity, mold in a natural location, low health risk pests, moderate pet hair in a pet friendly listing,
  natural amounts of dust, a smell that is not strong, listing dirty in spaces not immediately visible, worn furnishings, furniture stains,
  minor decor variations, minor undisclosed rules.

USEFUL DISTINCTIONS:
  - Mold near a running sink or shower that wipes away = mold in a natural location, NOT high risk mold.
    High risk mold threatens health and needs professional inspection.
  - Trash strewn through the listing = trash around the listing (HIGH). Trash left in receptacles or barrels = trash left behind in trash barrels (LOW).
  - Pet hair in a pet friendly listing that a guest should reasonably expect = moderate, NOT significant.
  - Minor decor variations covers physical redecoration. If AI or other digital technology likely created the inaccuracy (AI watermarks
    or garbled text in images) → treat as major aesthetic discrepancy.
  - If AI or other tech is used to edit flaws, hide damage, or add amenities or attributes NOT part of the listing, select the violation
    that best represents the underlying inaccuracy. Example: AI shows a pool that does not exist → log a missing critical amenity.
```

### 5.7 Check-In Issues: The One-Hour Test (§R5, canonical)

```
RULE: every check-in violation is keyed to the guest being UNABLE TO CHECK IN WITHIN ONE HOUR after the stated check-in time.

Hard to locate: the guest cannot find the listing, including when the address is incorrect.
Unclear instructions: the instructions from the host are unclear. If they are unclear to you, they will likely be unclear to the guest.
Trouble with lock: a locked entrance or door, or a key or code that does not work. Also covers a guest reaching out about a past
  reservation where they could not physically check in and is seeking a refund.
Unresponsive host: a confirmed reservation where the host is not responding, and the guest made attempts to contact the host or co-host.
Had to wait: the guest cannot enter within an hour after the stated check-in time, OR cannot access the listing for more than one hour
  at any time during the stay, where the access issue is a host-controlled circumstance.
Hard to get inside: a physical barrier or limitation that was not disclosed before.

Mapping (S6): a live person reporting a problem reaching the listing at check-in → Home host is late or unresponsive at check-in time.
  A guest who cannot work out how to get in → You don't know how to check in.
  A guest requesting a refund for a past reservation where they could not physically check in is still an On Trip check-in issue, NOT Safety.
```

### 5.8 Host Response Time Standards (§R6, canonical)

Pre-trip:

| Check-in is... | Required host response |
|---|---|
| More than 7 days away | Within 5 days of initial guest contact |
| 5 to 7 days away | Within 3 days |
| Less than 5 days away | Within 12 hours |

On trip:

| Condition | Required host response |
|---|---|
| Within 72 hours of check-in, or trip is ongoing | Within 12 hours |
| Within 1 hour of check-in, or when a trip issue arises | Within 1 hour |

Appropriate host contact hours for on-trip issues:

| Host type | Contact hours (local time) |
|---|---|
| Managed host | 9:00 AM to 8:00 PM |
| Hotel on Airbnb host | 24/7 |
| Any other host | 8:00 AM to 8:00 PM |

### 5.9 Destination Choice: One-Line Deciders (S8, canonical)

```
- Someone is in danger, was hurt, or is being threatened right now → Safety.
- A hazard or defect with no injury → On Trip if it is a homes defect; Trust if it is a proactive hazard report with no incident.
- Money owed for damage or an injury claim → Claims.
- Account, fraud, identity, screening, or a restricted or prohibited listing → Trust.
- A routine guest issue, refund status, or host-side guest behaviour → Resolutions.
- WHO IS REPORTING DECIDES THE PATH FOR ON TRIP-SHAPED ISSUES:
    A GUEST reporting a homes issue → On Trip, Resolutions, using one of the 14 On Trip contact reasons.
    A HOST reporting the same kind of issue about their own listing or booking → Resolutions.
    Air conditioning, cleanliness, amenity, accuracy, check-in readiness and similar are guest-reported On Trip reasons only.
- HOST CANNOT HOST → Contact Reason: I'm unable to host a reservation → Resolutions, workflow Cancellations by host for homes.
    Use this the moment the host says the place cannot be used: a broken air conditioner, a failed repair, no water, no power, a listing
    taken off the platform, a double booking, or any other reason the stay cannot go ahead.
    The subject of the defect does not matter; the host being unable to host does.
- DO NOT use "I'm uncomfortable with this reservation" for a physical defect. That reason is for a guest or host who wants help cancelling
    because they are uncomfortable with the reservation (e.g., shared living space or disclosed cameras).
    Unable to host = factual inability. Uncomfortable = preference.
- "I'm no longer able to host this reservation" appears in the Regulatory Response article and is a different, narrower case:
    a US-only request for documentation that the host is not actively hosting, where a cancellation is created as a separate case.
    Do NOT use it for an everyday host cancellation.
- A HOST report must always be marked UNCONFIRMED in the record, with the reason for that marking stated. The host is reporting on someone
    else's conduct. Never record a host-relayed fact as confirmed.
```

### 5.10 Evidence, FTND / FTB / FLR Rules (§R7, canonical)

```
SUFFICIENT EVIDENCE: the reported issue violates policy AND it is more likely than not (confidence ABOVE 50 percent) that a violation occurred.
  LIKELY CONCLUSIVE: a photo or video taken during the incident; an explicit or implicit admission by the accused through video or the Airbnb platform.
  MAYBE CONCLUSIVE (depending on circumstances): message thread or review history that corroborates the allegation; statements by witnesses.
INSUFFICIENT EVIDENCE: the issue would violate policy but confidence is below 50 percent, OR it is a tie.
EVIDENCE NOT POSSIBLE: where the issue cannot be documented (e.g., an odor) → support the guest AS IF sufficient evidence had been provided,
  but do NOT record a violation against the host unless additional evidence suggests it occurred.
NO EVIDENCE AT ALL: if the guest has no documentation, ALWAYS ask whether they can take photos or videos or provide correspondence screenshots.

FIRST TIME NO DOCUMENTATION (FTND), FIRST TIME BOOKER (FTB), and FIRST LATE REPORT (FLR): one-time exemptions selectable in the guide.
  The guide checks the account flag and decides whether the exception has already been used.
IF the guest cannot provide anything AND FTND or FTB applies:
  still contact the host and explain the issue.
  IF the host accepts the issue → treat as sufficient evidence.
  IF the host does NOT accept it → do not mediate further; continue with the guide.
```

### 5.11 Refund and Compensation Rules (§R8, canonical)

```
- Always communicate the TOTAL refund amount to the user. NEVER communicate the percentage per night.
- HIGH severity, proof exists:
    Guest stays or stayed the full reservation → 30 percent of impacted nights from the host.
    Guest leaves early → 30 percent of impacted nights PLUS a 100 percent refund of all nights not spent.
- LOW severity, proof exists (whether the guest stayed or left early) → 10 percent of impacted nights from the host.
- NO VALID PROOF → the guide substitutes an Airbnb-funded policy exception refund; the specialist educates the guest that proof and
  timely reporting are required for a fair outcome.
- Host offered a refund AND the guest agreed → help the host process it. No host violations are recorded when mediation succeeds.
- UNMET FINANCIAL COMMITMENT: if the host did not agree or did not respond, inform the guest that Airbnb will issue the promised refund,
  then process the money action so it is adjusted from the host payout.
- Never take additional losses outside the Nova Guide. If additional compensation is needed, the Team Lead adjusts it.
```

### 5.12 Goodwill and Discretionary Compensation (§R9, canonical)

```
- Goodwill gestures must be issued through the On Trip Nova Guide. The guide suggests a BAND based on Gross Booking Value and issue severity,
  NOT a dollar figure. Anything above the upper limit needs lead approval.
- Offer COUPONS FIRST. Offering more than the limit should be rare and needs a reason (e.g., a special event or a frequent guest).
  Offering less is fine when the reservation value is low.
- Goodwill reasons (exact list): backlog impact; bridging refund discrepancies; CS mistake; first time undocumented or FTB; host-related
  check-in issues; hotel reimbursement; issue was disclosed in the listing description; meal or transportation reimbursement; rebooking
  assistance; service quality issue or bad reservation experience; social media threat; special event or occasion; frequent traveller; other.
- A guest threatening or already retaliating on social media is categorised as the goodwill reason "social media threat".
  It is NOT a Safety trigger on its own.
- Rebooking support must be provided in the rebooking section of the guide, NOT logged as a discretionary loss.
```

### 5.13 Cure and Confirm and Listing Blocks (§R10, canonical)

```
- Certain violations are severe enough to require cure and confirm.
- All inaccuracies from AI-generated or digitally altered imagery are subject to cure and confirm. Where the violation would not normally cancel
  reservations, upcoming reservations are NOT cancelled and there is NO deadline to remove the imagery, but the listing stays BLOCKED until the
  inaccuracy is resolved.
- ACCEPTABLE DOCUMENTATION:
    Accuracy or amenity issues: the host corrected the listing description AND notified impacted upcoming guests, removed all inaccurate AI or
      digitally altered imagery, AND documented the fix through photos, recordings, or repair receipts.
    Cleanliness issues: an official cleaning or inspection document.
- HOSTS GET 48 HOURS. If unreachable, call and email a final notice. If the host responds and asks for more time, up to 1 extra week can be
  granted, with reservations checking in during that window cancelled and rebooking offered to guests starting within 48 hours.
- Only block listings when the host has NOT already resolved the issue.
```

### 5.14 Transfer Boundaries OUT of On Trip (§R11, canonical)

```
TO SAFETY: when a guest is experiencing an active safety issue happening in real life in addition to the cleanliness, vermin, accuracy,
  amenity, or bait-and-switch issue. This is the DUAL-REPORT case: classify the Safety reason, and note the on-trip issue in the summary.
TO TRUST: bait and switch. Examples include location not as advertised (e.g., beachfront but far from the beach); promised entire home
  but a shared space or room; a pool or other major amenity missing or inoperable; or guest documentation showing the listing is significantly
  different and inferior to the online description. Contact reason: Listing doesn't match online description.
TO RESOLUTIONS SE: when an on-trip homes issue has a linked service or experience reservation.
TO CLAIMS: any homes property damage report.
TO CANCELLATIONS BY HOST FOR HOMES: any issue that will cancel a future reservation.
TO BOOKING FOR SOMEONE ELSE: authorized booking on behalf of someone else, BOBO.
TO THIRD-PARTY BOOKINGS: unauthorized third-party booking.
TO REGULATORY RESPONSE: an allegation that the host's listing is illegal, or any discrimination, data-privacy, legal-threat, or regulator-contact
  element. See Module 6.
- A guest requesting a refund for a past reservation where they could not physically check in is still an On Trip check-in issue, NOT Safety.
- REPEAT CONTACT AFTER THE CASE CLOSED: do not duplicate the case or start a new guide. Mediate, use the follow-up guide if available,
  and escalate to the Team Lead only if further funds are needed.
```

### 5.15 Service-Level Notes That Affect Classification (§R12, canonical)

```
- A guest who reports a noise or construction issue through On Trip, where the noise is prolonged, disruptive, and undisclosed before booking,
  and where NO neighbor has complained and NO party is being reported, is UNEXPECTED NOISE: a Non-Safety On Trip violation.
  The MOMENT a neighbor complaint or a party appears in the caption, this drops away and the case is Part 1 Safety instead.
- Bed bugs are handled inside On Trip, NOT as Dangerous animal.
- Security cameras and recording devices are explicitly OUT OF SCOPE here and route to the Safety camera reasons (#9, #20).
- A guest asking to cancel because a neighbouring noise or an on-trip defect spoiled the stay is still Non-Safety unless the caption shows a
  Part 1 trigger. A neighbor complaint and a party or event are BOTH Part 1 triggers, so either one makes this Safety.
```

### 5.16 Destination Lookup: Trust (§S4)

```
Use when the issue is platform integrity, account security, fraud, restricted listings, or screening, NOT personal safety.
- Trust communicates with users by EMAIL, not message thread. Do not assign cases directly to a Trust specialist. Do not promise a phone call.
  If you must refer to the specialist, call them the Case manager and NEVER disclose the name.
- A VALID TRUST CONTACT REASON must be selected, or the case bounces back as open.

TRUST CONTACT REASONS AND WHAT BELONGS THERE:
  - Appealing an account suspension or removal: a suspended host or guest appealing or asking about a restriction on their OWN account.
    Do NOT use for someone contacting about ANOTHER person's suspended account.
  - Login or password issues, including any account restriction applied to the account, by type and status.
  - Being prevented from booking: an account restriction, or unverified identity. Do not offer workarounds.
  - Reporting prohibited content: spam or inappropriate messages from a host or guest.
  - Report unauthorized changes to your account: account takeover, including a non-malicious ATO where two accounts share a phone number.
    If an ATO involves a personal safety issue, such as an unauthorized active reservation with a bad actor at the listing, use a Safety contact reason instead.
  - Report phishing or a suspicious link.
  - Verifying your identity, including failed photo match for a policy reason and inability to upload ID for accessibility reasons.
    General verification questions do not qualify.
  - Your coupons and credits: coupon or referral fraud, influencer and travel blogger cases, cashout of credits through a fake reservation,
    rebooking coupon abuse.
  - Host requesting money outside Airbnb after already being educated: escalate to Trust; if criteria are not met, use Report of a payment scam.
  - Child exploitation imagery review. Never download, store, or distribute the content, never request visual confirmation,
    and do not transfer the reporter's case.
  - Reporting someone's criminal record: requires online or offline public evidence such as an arrest or court record, mugshot, news article,
    or a registry match. Do NOT transfer for: an active arrest during a reservation; lifestyle content on social media; a bare claim with no record;
    a third-party report without the Airbnb account or listing; discrimination-only reports; or personality conflicts.
  - Home doesn't match online description when a host bait-and-switch caused Airbnb to place a flag on the listing, and the host contacts about that flag.
  - Reporting a listing that violates Airbnb's standards: restricted and prohibited listings. Any safety risk inside the report, such as user harm
    or sexual assault, goes to Safety instead.
  - Party content enforcement when a host asks about an attractive-nuisance flag placed on their listing.

COMMON INCORRECT TRANSFERS TO TRUST (route elsewhere):
  A high-risk reservation review decision → Reservation status.
  Fraudulent duplicate listing → Fraudulent Listings & Behavior.
  User suspended by Collections → Collections.
  Offensive language or images confined to the listing → Reporting a listing, message, or profile.
  Police officer asking for information → Law Enforcement contact.
  Active arrest at the listing during a reservation → Safety.
  Missing keys and lock changes → Host Damage Protection.
  Community disturbance → Community disturbance article.
  Unauthorized charge on a payment method → Unauthorized charges.
  Data privacy incident, non-malicious ATO → Data privacy incident.
```

### 5.17 Destination Lookup: Claims (§S5)

```
Use for property damage, theft, and injury claims, NOT for live safety risk.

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

- HOST LIABILITY INSURANCE or EXPERIENCES AND SERVICES LIABILITY INSURANCE: if a claim already exists and is in progress with the third-party
  adjuster or carrier, REDIRECT the user there and do NOT share the AirCare status. Transfer to Claims only when the question is unrelated to
  the existing claim but is about an AirCover issue.
- DAMAGED OR STOLEN GUEST PROPERTY: transfer. URGENT if the reservation is active, begins within 6 hours, ended fewer than 6 hours ago,
  or has media, legal, or White Glove involvement. Otherwise NON-URGENT.
- HOST DAMAGE PROTECTION: a host in the normal flow submits a Resolution Center reimbursement request FIRST. Educate full-access co-hosts and
  listing owners to submit the RC request rather than transferring.
- Do NOT transfer to Claims for: how to submit a claim; inquiries unrelated to a new or ongoing claim; policy or terms questions with no claim;
  reservation payment questions; cancellation questions unrelated to a claim; a full-access co-host who is not the request manager asking about
  an existing reimbursement; safety inquiries with no property damage or injury (use Safety); guest travel insurance; or stay protection in Australia.
- A SERVICE OR EXPERIENCE HOST reporting guest-caused damage goes to Resolutions Services and Experiences, NOT Claims.
```

### 5.18 Destination Lookup: Resolutions, General and On Trip (§S6)

```
Resolutions owns on-trip guest issues and complex escalations.

- PROBLEMS WITH THE RESERVATION: ALL 14 On Trip contact reasons route here, into the On Trip Support workflow (Section R). Use the exact names (5.3).
    Key ones to get right:
    - A listing that is not clean, not set up, or not accessible at check-in = "Listing isn't ready for check-in", NOT "Broken or missing amenities".
    - A missing or broken appliance or amenity, such as an air conditioner that will not cool = "Broken or missing amenities".
    - A live person reporting a problem reaching the listing at check-in = "Home host is late or unresponsive at check-in time".
    - A guest who cannot work out how to get in = "You don't know how to check in".
- CONFIRMING RESERVATION STATUS: host or guest wants to confirm or ask about reservation status. Workflow: Reservation status.
- PROBLEMS WITH GUESTS, HOST REPORTING: early or late check-in or checkout, or keys missing or late, or a guest who checked in an hour or more early,
    has not checked out by the agreed time, or has not returned keys within an hour of checkout. Workflow: Guest violation of listing access rules.
- UNAUTHORIZED GUESTS OR PROHIBITED PETS reported by the host. Workflow: Guest standard house rule violations.
- GUEST ISN'T RESPONDING TO MESSAGES. Workflow: Guest is late for check-in, Guest not responding.
- CANCELLATIONS AND REFUNDS: refund eligibility questions, checking refund or reimbursement status, requesting a refund of Airbnb service fees.
- DISPUTING A VIOLATION OF THE GROUND RULES FOR HOSTS, when the listing status is Needs attention.
- DO NOT transfer to Resolutions for: cleaning cost reimbursement requests (use the Guest cleanliness issue workflow), or a reservation with travel
  insurance or Australian stay protection (use those workflows).
- If a user mentions Experiences, Services, City hosts, Trips, or Immersions, and you are not trained on them, use Resolutions.
- Host-relayed reports: mark UNCONFIRMED (see 5.9).
- Tax, payout, listing setup, or registration → Resolutions (see Module 6 for the RR exceptions).
- A refund, fee, or amenity dispute where the user only says a lawyer will get involved, with none of the objective RR markers
  → stays with the underlying issue, normally Resolutions for a refund or fee question. A bare spoken threat is not an RR trigger.
```

### 5.19 Destination Lookup: Resolutions, Booking, Refunds, Host-Side (§S7)

```
Resolutions owns routine contacts across a very wide contact-reason list.

- INTERNAL USE: delete ticket or case, when a case was created by mistake, a spam case was pulled, or the case contains PII or a password.
  Also "No known contact reason" when the issue cannot be identified, including dropped calls, failed authentication, no stated issue,
  or the person does not need support.
- MANAGING LISTINGS AND HOST PAYOUTS:
    appealing a listing suspension, denial, or removal, including Fake Inventory RAV;
    managing listing details, including special requirements outside standard house rules, rule-set date issues, and bulk booking requirement changes;
    collecting local taxes, including PAN ID in India;
    income tax reporting and taxpayer collection for non-US, Italy tax withholding, and EU taxpayer information, including frozen payout for missing TPI;
    listing registration and regulations, including STR registration and legality of hosting questions;
    taxes withheld from payouts and Mexico tax regulations;
    missing or frozen payouts;
    payout method setup;
    compliance screening restrictions, suspended payout, a listing flag, and sanctioned countries.
- HOST CANCELLATIONS: a host who cannot host the reservation (broken amenity, failed repair, no water or power, double booking, or the listing
  being taken down). Contact Reason: I'm unable to host a reservation. Workflow: Cancellations by host for homes.
- Reservations with travel insurance or Australian stay protection route to those workflows rather than Resolutions.
```

### 5.20 Non-Safety Routing Quick Reference (from §S8, §R11, §S4–S7)

| Concern | Destination family | Workflow / contact reason |
|---|---|---|
| Physical defect, guest reporter, no injury | On Trip → Resolutions | One of the 14 On Trip contact reasons (5.3) |
| Physical defect, host reporter | Resolutions | Host-side; Cancellations by host for homes if unable to host (5.9) |
| Money owed for damage or injury claim | Claims | Claims criteria (5.17) |
| Account, fraud, identity, screening, restricted listing (no safety risk) | Trust | Trust contact reasons (5.16) |
| Routine guest issue, refund status, host-side guest behaviour | Resolutions | Section S6 / S7 |
| Bait and switch | Trust | Listing doesn't match online description |
| Proactive hazard report, no incident | Trust (or On Trip if homes defect) | See Conflict C-18 |
| Tax, payout, listing setup, registration | Resolutions | S7; RR exceptions in Module 6 |
| Discrimination, data privacy, legal, regulator | Regulatory Response | Module 6 |
| Physical danger, injury, threat right now | Safety | Module 1 (G1) |

---

---


---

## PART 5 — REGULATORY RESPONSE (verbatim from V22 Module 6; per-reason reorganization pending)

## MODULE 6: REGULATORY RESPONSE (RR) MATRIX (Section S9)

RR is not a Safety team and not a goodwill team. It takes cases carrying legal, regulatory, privacy, or civil-rights exposure.
Transfers depend on the correct contact reason: pick the reason first, then the workflow.
RR never outranks Safety (W1). RR fast triggers override the destination of an otherwise non-Safety complaint (Gate 2).

### 6.1 The Four Fast Triggers (RR-FAST, S9.1)

```
Heading (verbatim from source, truncated in source): "S9.1 THE FOUR FAST TRIGGERS: if any one appears, the destination is RR no matter what the original complaint w"

IF any one of the following appears, the destination is RR:

TRIGGER 1: A LAWYER OR A LEGAL DOCUMENT. ANY ONE of these is enough:
  - The person contacting us IS a lawyer or consumer body, claiming to represent the user.
  - The user attaches a letter from their lawyer, or court documents.
  - The user has sent a legal document addressed to Airbnb.
  - NOTE: a letter written by the user THEMSELVES is NOT equivalent to a lawyer's letter. On its own it triggers nothing.

TRIGGER 2: A NAMED REGULATOR OR LEGAL CHANNEL. The person names a regulator, consumer body, ombudsman, attorney general, tribunal, court,
  or media outlet, OR refers to a specific channel they will or have pursued the issue with. NAMING THE CHANNEL is what matters.

TRIGGER 3: A QUOTED LAW. The person cites a specific law: GDPR, CPRA, CCPA, Australian Consumer Law, Distance Selling Act, Fair Housing Act,
  KFTC guideline, or any equivalent.
  A bare opinion that something is "illegal" with NO law cited is NOT a trigger.

TRIGGER 4: A DEMAND PHRASE. "this will serve as notice", "this is a demand letter", "letter before claim", "letter before action".
  Local equivalents count: "mise en demeure" for French users; "diffida" for Italian users.

NOT A TRIGGER:
  - A SPOKEN THREAT TO TALK TO A LAWYER is NOT one of the four. A threat of legal action on its own, spoken with no lawyer involved, no letter,
    no document, no named channel, no quoted law, and no demand phrase, does NOT meet any trigger. It stays with the underlying issue.
    "I'll get a lawyer" or "my lawyer will contact you" alone is NOT enough.

EXCEPTIONS WHERE A THREAT OF LEGAL ACTION ALONE COUNTS:
  - DIGITAL ACCESSIBILITY: a user, lawyer, consumer association, regulator, or advocacy group threatening legal action or media escalation over a
    Digital Accessibility issue is RR.
  - NAMED CASES where the article attaches the threat to a specific trigger:
      * a user threatening legal action over the deletion of an officetel or goshiwon listing in Korea;
      * a guest threatening legal action because a reasonable-accommodation request was not fulfilled.
  Outside those named cases, the threat alone is NOT a trigger.
```

### 6.2 Discrimination: Always RR, Never Safety or Resolutions (S9.2)

```
DISCRIMINATION ROUTING:
  IF a home check-in is MORE THAN 48 HOURS away, OR checkout already happened,
     AND the user reports discriminatory content, speech, or treatment
     → transfer to RR.
  IF inside that window → follow the Nondiscrimination policy violations workflow.

- Discrimination reported OUTSIDE the platform, or written into a message or email → RR.
- IF a user says Airbnb's policy ITSELF is discriminatory → use Legal case against Airbnb OR Reporting discrimination.
- PREGNANCY AND REPRODUCTIVE CARE: ALL reports of related discrimination go to RR, regardless of whether the reservation is active or inactive.
- LEAD CREATES A SEPARATE NEW CASE when a user makes discriminatory remarks directed at an employee on a call.
    No public-facing message to the user.
    Notes MUST contain: a link to the original case; the nature of the hate speech; the statements WORD FOR WORD as said;
    an approximate timestamp within the call; and the date and approximate time of the call.
- Discriminatory messages reported through spam or inappropriate messages → RR via Reporting prohibited content.
```

### 6.3 Data Privacy, Deletion, and Access (S9.3)

```
ROUTE TO RR:
  - A phone number or email already verified on another account, so the user cannot verify or cannot create an account;
    OR the user receives reservation messages for a reservation they never made.
  - Account deleted without consent; a complaint about deletion; or a user who mentions deletion at all.
  - Partial deletion request from a user travelling to Japan; pushback about using the deletion portal;
    a user who wants to cancel or stop a deletion request within 7 days.
  - A ghosted user requesting data deletion; a third party asking to delete the account of a deceased or incapacitated person.
  - A guest asking to delete a sensitive image sent to a host in the message thread. Both parties can unsend within 24 hours, but that does NOT
    remove it from Airbnb systems, so PERMANENT REMOVAL is an RR escalation.
  - A user unable to delete a phone number from their own account online.
  - Deletion requested because of new Terms of Service, or a user requesting a previous version of the Terms.
  - Data privacy or sharing setting objections that the Help Center does not cover, INCLUDING objection to the sale of personal data.
  - Data access or portability requests WITH any S9.1 trigger present.
  - A "motion to quash" from a court: contact reason Other privacy and sharing settings.
```

### 6.4 Legal, Regulatory, and Consumer-Protection Contact (S9.4)

```
- If someone claims to represent a regulatory or consumer protection agency: confirm whether they have an Airbnb account.
    If NOT → use Creating a ticket for non-Airbnb users. Gather name, email, and reason for contacting, and put them in the notes.
- HOSTING REGULATIONS VIOLATION: the caller claims to represent local government, shares an official government document or legal notice,
    or reports hosting-legitimacy concerns outside a trip by citing a specific law.
- NEIGHBOUR COMPLAINTS, Neighbourhood Support tab: hosting legitimacy for a NON-EEA listing → RR.
    For an EEA listing, use the Digital Services Act (EU) and Online Safety Act (UK) workflow instead.
- LISTING OR ACCOUNT OWNERSHIP DISPUTE: collect name or names, email, link to the listing, and the specific claim.
    Explain ONLY that a colleague on another team will review it. Avoid statements or promises about the outcome.
- AUSTRALIAN CHANNELS: ACCC or another AU consumer body; NSW Fair Trading; Consumer Protection WA; any Australian court or civil and
    administrative tribunal such as NCAT, VCAT, SAT, TASCAT, SACAT; the Australian Human Rights Commission; or the Office of the
    Australian Information Commissioner.
- The SAME TRIGGER LOGIC applies to: US state attorneys general; the Better Business Bureau; the CFPB; the American Arbitration Association;
    Procon and Reclame Aqui in Brazil; and OCU in Spain.
- AU USERS alleging Airbnb's terms or policies are illegal, in breach of law, an unfair contract term, misleading or deceptive, or that prices
    were not as advertised, changed at checkout, or hid charges, PLUS any use of the phrase "consumer guarantee" → RR.
    The bare word "illegal" on its own does NOT warrant an RR transfer.
- PUBLIC HARASSMENT OF HOSTS: split the discrimination element into a separate RR case.
    ALSO transfer when a government official contacts us, OR there is a confirmed report of authorities being called to a listing because of guest behaviour.
```

### 6.5 Financial, Tax, and Registration Pushback That Goes to RR (S9.5)

Most tax and payout questions stay with Resolutions (5.19). These specific ones escalate to RR.

```
- A user who threatens to involve a regulator, or to file a case about data shared with a tax authority under SERR in Australia, or the equivalent
    in Mexico, India, Austria, or Brazil data-disclosure conversations.
- A user who claims Airbnb violated their privacy rights under GDPR or local law in a tax-data-sharing context.
- TAX EXEMPTION REQUESTS based on local law, including: a Canadian guest with a First Nations ID plus a listing on First Nations land;
    an Italian guest replying with the completed exemption form; or a host citing a specific law to opt out of collection and remittance.
- Taxpayer information errors that PERSIST after correct steps; a host who will not add TPI and pushes on a frozen payout;
    or a host who says they are not in an EU member state.
- US TAX-FORM PUSHBACK: a wrong 1099-K or 1042-S; paper filing; retroactive taxpayer changes; an ITIN or W-7 letter request;
    a request for Airbnb's EIN or W-9; requests on behalf of a deceased or incapacitated person; or a 1099 correction that survives the
    1099 Tax form correction section.
- WITHHOLDING REFUNDS limited by month or jurisdiction; Italy withholding opt-in or opt-out where the user has exhausted the online limit
    or changed three times; and India PAN or TCS refunds in the situations the article lists.
- REGISTRATION AND GOVERNMENT REGULATIONS:
    * a registration number error AFTER confirmed correct steps;
    * an appeal of a local-authority decision;
    * a letter, fine, or warning from a lawyer or government official naming Airbnb;
    * a host needing documentation that their listing was deactivated or has no upcoming reservations;
    * an address mismatch, denied, or pending status.
    Region-specific cases cover: New York City; British Columbia; Quebec; Ontario and Toronto; Prince Edward Island; Europe; Saudi Arabia; Dubai;
    Turkiye; Japan including Kyoto; Korea officetel and goshiwon; Australia NSW and Tasmania; and the US general list.
- A PAYOUT METHOD blocked by an incorrect country of residence.
- MISSING PAYOUTS or payout-less-than-expected ONLY when a tax levy or garnishment is the cause.
```

### 6.6 Accessibility, Service Animals, and Reasonable Adjustment: ALL RR (S9.6)

```
- Host denies or wants to cancel because of a SERVICE ANIMAL, or an EMOTIONAL SUPPORT ANIMAL in the jurisdictions where it is protected.
    Host asks for documentation, or charges pet or cleaning fees for an assistance animal. Host or guest cites a specific law about accepting
    the animal. Host requests an exemption from hosting assistance animals.
- An ASSISTANCE ANIMAL with unreasonable behaviour reported by a host: transfer ONLY when the host has reported it MORE THAN 5 TIMES.
    Five or fewer reports stay with the normal route.
- A guest reports that a listing's accessibility features were lacking, or feels discriminated against because of them.
- A guest or host asking for a phone call, or another form of reasonable adjustment, under disability or equality law, including for digital accessibility.
- A reasonable adjustment request that is denied and reported, OR where it is unclear whether the request and timeline are reasonable,
    OR the guest threatens legal action because the accommodation was not met.
- A host appealing a listing removal where the listing carries a listing-level note that it cannot be activated because of a
    reasonable-accommodation issue: transfer with contact reason REPORTING DISCRIMINATION.
- A host damage protection request that mentions a Service Animal anywhere, or an Emotional Support Animal in California or New York.
- ECS HAND-OFF: ALSO create a separate ECS case when a guest reports refusal of service or differential treatment over an assistance animal,
    their home reservation is active from 48 hours before check-in through checkout, AND they have confirmed they want rebooking help.
```

### 6.7 Reviews, Intellectual Property, and Content (S9.7)

```
- REVIEW REMOVAL where private information appears: medical or psychological information about the reporter; private information plus a
    discrimination element; the author already has 2 or more strikes for private information; or the content is clearly not something that would
    ordinarily be public after you recheck the category definitions and consult a team lead.
- A review mentioning service animal, emotional support animal, ESA, support animal, or assistance animal, or referring to the reporter's dog as one.
- REVIEW DISCRIMINATION CLAIMS of any kind.
- COPYRIGHT OR TRADEMARK CLAIMS, plagiarism complaints, and misuse of Airbnb's brand, name, or logo. Never grant permission to use Airbnb's
    trademarks. ALSO transfer when a reporter has had no response to a complete notice for MORE THAN 30 DAYS.
- A reporter asking to change the name or pronouns used in past reviews because of gender identity or a change of gender identity.
    General name errors and wrong-noun corrections are NOT transfers.
- SLANDER, LIBEL, OR DEFAMATION: transfer ONLY if the reporter uses one of those words EXPLICITLY AND there is no other policy reason to remove
    the review. Any other content violation in the review stays with Resolutions.
- RESTRICTED AND PROHIBITED LISTINGS where Airbnb must restrict because of local law or legal risk; and ANY contact mentioning slave quarters,
    slave dwellings, plantation homes, or housing for enslaved people, which is handled with the dedicated Regulatory Response wording reserved
    for that subject.
- OFFSITE PAYMENT REQUESTS where the guest cites a specific law, or the host adds fees for an assistance animal.
- CO-HOST OR CO-HOST NETWORK: a government or regulator complaint received by a co-host; an ownership dispute between a host and a network
    co-host; or a network co-host lacking the required licence to manage a property. That last one is about the co-host's OWN licence,
    NOT listing registration.
- VULNERABLE USERS: reports of slander, libel, or defamation using the explicit words; reports of discrimination; or a lawyer's letter or court documents.
```

### 6.8 Account Suspension and Appeal Pushback (S9.8)

```
- Appealing a suspension NORMALLY belongs to Trust. Send it to RR when the suspended user is asking about tax, data access, or data deletion,
    or is pushing back on data subject rights.
- Also send to RR when, after the appeal review, the suspension is cleared for its original reason BUT the user remains suspended for a different
    reason that carries a discrimination, legal, restricted-listing, resource-abuse, or city-registration element.
- A GUEST-QUALITY SUSPENSION goes to RR ONLY when it originated from a neighbour complaint AND Regulatory Response already has a case on that
    user's profile. Do NOT transfer any other guest-quality case.
```

### 6.9 Explicit Do-Not-Transfer Exclusions (S9.9, canonical)

```
- The bare word "illegal" with no law cited, no regulator named, and no legal document.
- A general policy question, or a complaint that is upset but has no legal, regulatory, privacy, or discrimination element.
    Those follow the normal destination in S8 (5.9).
- Health and safety requirements for stays, including mask and vaccination discrimination claims: only the Nondiscrimination policy route qualifies.
    If the user claims discrimination for wearing or not wearing a mask, do NOT transfer.
- COVID-19 cancellation for South Korea with no discrimination report.
- A host damage protection request with NO assistance-animal element.
- A slander or defamation claim where the reporter did NOT use those words.
- General name errors, wrong-noun corrections, and identity-related naming requests with NO gender identity element.
- Non-urgent tax and payout questions that the S9.5 list does not cover.
- Guest travel insurance or Australian stay protection data requests follow their own workflows, unless an S9.1 trigger or a discrimination element is present.
```

### 6.10 Region and Product Lookup (S9.10)

```
The source section "S9.10 REGION AND PRODUCT LOOKUP" is present but EMPTY (no content in the source). Nothing is omitted. See Conflict C-15.
```

### 6.11 Module 6 Routing Summary

| Trigger or signal | Destination |
|---|---|
| Lawyer, legal document, named regulator or channel, quoted law, demand phrase (S9.1) | Regulatory Response |
| Discrimination, more than 48h before check-in or after checkout | Regulatory Response |
| Discrimination, inside 48h window, before checkout | Nondiscrimination policy violations workflow |
| Data privacy or deletion (S9.3) | Regulatory Response |
| Tax/registration items in S9.5 | Regulatory Response |
| Assistance animal, accessibility, reasonable adjustment (S9.6) | Regulatory Response |
| Review discrimination, IP, slander/libel with explicit words (S9.7) | Regulatory Response |
| Bare "illegal", mask/vaccine discrimination, Korea COVID cancellation, etc. (S9.9) | NOT Regulatory Response (normal destination, S8) |

---


---

## PART 6 — APPENDICES (verbatim from V22)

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

## APPENDIX B: COVERAGE MAP (Source → Module)

Every top-level source part, category, and section is mapped below. No source content is marked "summarized away".

| Source element | Where it lives |
|---|---|
| how_to_use | Header; Module 1.0 |
| Part "CLASSIFICATION ACCURACY & BOUNDARY CHECKS": §1 Strict Evaluation Hierarchy | Module 1.0, 1.1–1.5 |
| §2 Multi-Violation Priority Hierarchy (Tiers 1–4) | Module 1.2 |
| §2B Multiple Concerns: which single reason wins (rules 1–4, where others go, recurring patterns, what never happens) | Module 1.6 |
| §3 Grey-Area Tie-Breakers, items 1–13 (count note C-09) | Module 2.1 (#1–#13), Module 2.2, 2.3 |
| §4 Multi-Part Call Escalation Rule | Module 1.7 |
| §5 Frontline Triage & Probing Guardrails | Module 3.9 (PG-1 to PG-3); Module 4 #22–#24 |
| §6 Urgency and Active Reservation (active window, labels, always urgent, urgent by condition, always non-urgent, #18/#19 split, everything else, source note) | Module 3.1–3.7 |
| §7 What Safety Escalation Means | Module 1.8 (ESC-1 to ESC-9); Module 3.8 |
| §8 Boundaries from the live article (neighbor-illegal, fraudulent listing, offensive listing, police, missing keys/lock change, camera disclosure gate) | Module 2.3; SPLIT-CAM (Module 2.1 #8) |
| Part "UNIVERSAL EXCLUSION: SAFETY GHOSTING" | Module 1.1 (G0) |
| Part 1: all 24 Standalone Safety Contact Reasons | Module 4 (#1–#24) and Module 1.2 index |
| Part 2: all 7 Non-Safety Categories | Module 5.1 |
| Part 3: Section A (community disturbances and severity) | Module 4 #2 |
| Part 3: Section B (Operational Definitions: Offsite Booking, Ongoing Life Safety Incident) | Module 4, Section B block (before #1) |
| Part 3: Section C (Dangerous Animals) | Module 4 #3 |
| Part 3: Section D (Injury severity, death, incapacitation) | Module 4 #4 |
| Part 3: Section E (Drugs & Content Policy) | Module 4 #5 |
| Part 3: Section F (Harassment, Threats & Stalking) | Module 4 #7, #8 |
| Part 3: Section G (IPV) | Module 4 #11 |
| Part 3: Section H (Listing safety, break-ins, 8-category hazard guide) | Module 4 #13 |
| Part 3: Section I (Neglect and Endangerment) | Module 4 #15 |
| Part 3: Section J (Physical Privacy Intrusions) | Module 4 #16 |
| Part 3: Section K (Physical Violence) | Module 4 #17 |
| Part 3: Section L (Security Cameras, Recording Devices & Noise Monitors) | Module 4 #20 |
| Part 3: Section M (Sex Work) | Module 4 #21 |
| Part 3: Section N (Sexual Assault & Misconduct) | Module 4 #22 |
| Part 3: Section O (Weapons & Dangerous Objects) | Module 4 #19 |
| Part 3: Section P (Trafficking or Exploitation) | Module 4 #24 |
| Section Q1 (Weapons definitions) | Module 2.4 Q1 |
| Section Q2 (Listing Safety hazard tiers) | Module 2.4 Q2 |
| Section Q3 (Physical Privacy definitions) | Module 2.4 Q3 |
| Section Q4 (Physical Violence definitions) | Module 2.4 Q4 |
| Section Q5 (Neglect and Endangerment definitions) | Module 2.4 Q5 |
| Section Q6 (Trafficking definitions and signals) | Module 2.4 Q6 |
| Part "ON TRIP SUPPORT": R1 scope | Module 5.4 |
| R2 14 On Trip contact reasons | Module 5.3 |
| R3 Four pillars | Module 5.5 |
| R4 Violation taxonomy and severity | Module 5.6 |
| R5 One-hour check-in test | Module 5.7 |
| R6 Host response SLA | Module 5.8 |
| R7 Evidence standard and FTND/FTB/FLR | Module 5.10 |
| R8 Refund and compensation | Module 5.11 |
| R9 Goodwill and discretionary compensation | Module 5.12 |
| R10 Cure and confirm and listing blocks | Module 5.13 |
| R11 Transfer boundaries out of On Trip | Module 5.14 |
| R12 Service-level notes | Module 5.15 |
| Part "DESTINATION" S1 Phone vs case split | Module 1.8 (ESC-1 to ESC-7) |
| S2 Not a call: where every Safety reason goes (table) | Module 1.8 Safety Destination Table |
| S3 Safety destination quick table | Module 1.8 Quick table |
| S4 Destination Trust | Module 5.16 |
| S5 Destination Claims | Module 5.17 |
| S6 Destination Resolutions (General and On Trip) | Module 5.18 |
| S7 Destination Resolutions (Booking, Refunds, Host-side) | Module 5.19 |
| S8 Destination choice one-line deciders | Module 5.9 (and 5.20 quick reference) |
| S9 Destination Regulatory Response (intro) | Module 6 intro |
| S9.1 Four fast triggers | Module 6.1 |
| S9.2 Discrimination | Module 6.2 |
| S9.3 Data privacy, deletion, access | Module 6.3 |
| S9.4 Legal, regulatory, consumer-protection contact | Module 6.4 |
| S9.5 Financial, tax, registration pushback | Module 6.5 |
| S9.6 Accessibility, service animals, reasonable adjustment | Module 6.6 |
| S9.7 Reviews, IP, content | Module 6.7 |
| S9.8 Account suspension and appeal pushback | Module 6.8 |
| S9.9 Do not transfer to RR | Module 6.9 |
| S9.10 Region and product lookup | Module 6.10 (empty in source; C-15) |

Non-Safety Part 2 categories 1–7, and Non-Safety noise routing, are covered in Module 5.1 and Module 1.4.
