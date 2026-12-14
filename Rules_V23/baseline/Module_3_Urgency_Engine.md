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
