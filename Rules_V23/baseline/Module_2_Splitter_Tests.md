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
