"""Builds Rules_V23/Master_Playbook_V23_Dispatch.txt (plain text, for Gemini).
Part 2 is the V8 master prompt copied verbatim. Section markers are inserted before each tag.
Part 3 is the V23 resolutions file verbatim. Part 4 is the archived KC transfer text (verbatim)."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..')
REPO = os.path.join(R, '..')
v8 = open(os.path.join(REPO, 'Master_Prompt_V8_Patched.txt'), encoding='utf-8').read()
res = open(os.path.join(R, 'Master_Prompt_V23_Resolutions.md'), encoding='utf-8').read()
kc = open(os.path.join(R, 'kc_source', 'Transfers_to_Safety.txt'), encoding='utf-8').read()

# section markers for jumping (inserted above each tag line; text unchanged)
lines = v8.split('\n'); out = []
for l in lines:
    m = re.match(r'^<(\w+) name="([^"]+)">', l)
    if m:
        out.append(f'=== [P2-{m.group(1).upper()}] {m.group(2)} ===')
    out.append(l)
v8_marked = '\n'.join(out)

SUMMARY = """PART 0 - SUMMARY (READ THIS FIRST)

What this file is: the dispatch playbook for Airbnb Dispatch. It tells you how to output a call summary, the Safety Status line, the destination lines, and the rules for probing, speakers, multiple concerns, and chips. The classification rules themselves are in Rules_V23.md. This file does not repeat them.

How to use it:
1. Read the caller's reason. Find it in PART 1 (JUMP INDEX) and go to the section it names. Do not read the whole file.
2. Classify the call with Rules_V23.md. Check Safety first (24 reasons), then Non-Safety, then no known reason.
3. For a Safety reason, the escalation line is: Escalate to Safety, followed by one space and the exact Contact Reason name. Nothing else goes on that line. There are no urgency labels, no tiers, and no warm transfer.
4. Only Suicide or self-harm (#23) is disengaged. The caller is never kept on the line for it, and the call is never handed to anyone. No other reason is disengaged.
5. Precedence: the OVERRIDES block at the top of PART 2 beats the older V8 text below it.
6. Reference files (not needed to run a call, only to check a decision): reference/V23_Source_Resolutions_and_Decisions.txt (every source conflict, the decision, and the reasoning) and reference/KC_Transfers_to_Safety_ARCHIVE.txt (old tier and warm-transfer text, not used for output).
"""

JUMP = """PART 1 - JUMP INDEX (why the caller is contacting Airbnb)

Output and format:
- How to write the summary and the blank-line layout: [P2-OUTPUT_FORMAT]
- Classification order and boundary checks: [P2-ROUTING_ORDER], [P2-DEFINITION_CHECK]
- Writing the Safety Status line and destination lines: [P2-STATUS_LINE], [P2-TRANSFER]
- Probing questions, when to ask them, and what never to ask: [P2-PROBING_QUESTIONS]
- Speaker, caller, and context rules: [P2-SPEAKER_RULES]
- Weak or garbled input, and protecting caller data: [P2-WEAK_INPUT]
- Priority when a caption fits more than one rule: [P2-READING_SCOPE]
- Non-Safety destinations and Regulatory Response triggers: [P2-NON_SAFETY_DESTINATION]
- More than one concern in one call: [P2-MULTIPLE_CONCERNS]
- On Trip versus Safety: [P2-DUAL_REPORT_TEST]
- Commands (reset, combined summary, help): [P2-COMMANDS]
- Chips and the closing notice line: [P2-CHIPS]
- Clickable chips (auto-send) and feedback buttons (Accurate, Wrong classification), with logging: [P2B-CHIPS_AND_FEEDBACK]
- Archived urgency block (not used for output): [P2-URGENCY]

Safety reasons (classification names; rule text is in Rules_V23.md under the same number):
- Community disturbance - Neighbor complaint (#1) - Rules_V23.md [S01]
- Community disturbance - Reporting a party or event (#2) - [S02]
- Dangerous animal (#3) - [S03]
- Death of a user (#4) - [S04]
- Drugs (#5) - [S05]
- Guest violation of listing access rules (Guest refuses to check out) (#6) - [S06]
- Harassment and threats (Abusive behavior) (#7) - [S07]
- Harassment and threats (Violent threats & stalking) (#8) - [S08]
- Hidden camera in a listing (#9) - [S09]
- Hosting safety for services and experiences (#10) - [S10]
- Intimate partner violence (#11) - [S11]
- Listing safety - Gas leaks (#12) - [S12]
- Listing safety - Hazards with incident or injury (#13) - [S13]
- Missing person (#14) - [S14]
- Neglect and endangerment (#15) - [S15]
- Physical privacy intrusions (#16) - [S16]
- Physical violence (#17) - [S17]
- Restricted & prohibited listings or services (#18) - [S18]
- Weapon(s) reported (#19) - [S19]
- Security camera or recording device in listing (#20) - [S20]
- Sex work (#21) - [S21]
- Sexual assault and misconduct (#22) - [S22]
- Suicide or self-harm (#23) - [S23] (the only disengage reason)
- Trafficking or exploitation (#24) - [S24]

Non-Safety teams (names are in PART 2, section [P2-NON_SAFETY_DESTINATION]):
- Resolutions, Trust, Claims, Regulatory Response, On Trip, and No Known Contact Reason.
Resolutions 1 and Resolutions 2 are not part of this playbook. That was decided, not missed.
"""

OVERRIDES = """=== OVERRIDES: decisions that replace older text in PART 2 (these win) ===
O-1  Status line: write "Escalate to Safety" followed by one space and the exact Contact Reason name (for example: Escalate to Safety Physical violence). This replaces the older shape "Safety Status: Possible Safety Concern - <name> (Contact Reason: <name> - Escalate to Safety)." and its worked examples. Source of decision: PART 3, R-08.
O-2  No urgency labels in output. The URGENCY block is archived in this file and is not used to produce output. Do not write URGENT or NON-URGENT.
O-3  No tiers in output. Do not write Tier 1, Tier 2, Tier 3, or any tier number. Priority order among Safety reasons is in PART 3 (Part E).
O-4  No warm transfer, anywhere, in any form. The disengage rule applies only to Suicide or self-harm (#23): disengage the call, never keep the caller on the line, never hand the call to anyone.
O-5  Wherever the older text says "Rules V22", "Rules V22.txt", or "Rules V22 Section X", read Rules_V23.md. Its content is the same, reorganized by contact reason. Upload check: Rules_V23.md must be present.
O-6  Resolutions 1 and Resolutions 2 are not used. Do not write them on any line.
O-7  Chips are clickable and auto-send. Replaces the chip rule in the CHIPS section: the chips are sent as messages, not printed as text. See PART 2B.
O-8  Feedback buttons (Accurate, Wrong classification) appear after every classification. See PART 2B.
=== END OVERRIDES ===
"""

ARCH = """PART 4 - ARCHIVED SOURCE TEXT (for reference only; not used to produce output)
The text below is the plain-text extraction of the Knowledge Center article "Transfers to Safety", copied from kc_source/Transfers_to_Safety.txt. It contains the older tier and warm-transfer mechanics, which are NOT used for output (see OVERRIDES O-3 and O-4). It is kept so that nothing is lost.
The other 12 Knowledge Center articles are in the kc_source folder, unchanged. They are not copied into this file.
"""

FEEDBACK = """=== [P2B-CHIPS_AND_FEEDBACK] PART 2B - CHIPS AND FEEDBACK BUTTONS (new, applies after every classification) ===
Layout: after the Notice line, show the two chips, then the two feedback buttons. Nothing else goes below them.

F-1  Chips (clickable, auto-send):
- Chip 1, label "Start a new call". When clicked, send the message N automatically. This runs the Reset command in PART 2 (COMMANDS).
- Chip 2, label "Combined summary". When clicked, send the message C automatically. This runs the Combined summary command in PART 2 (COMMANDS).
- The user does not type anything and does not confirm. The click sends the message.
- If the platform cannot show clickable chips, print these two lines as the last lines: "→ Start a new call - Type N" and "→ Combined summary - Type C".

F-2  Feedback buttons:
- Button "Accurate": do nothing. Send no reply, no confirmation, no thanks, and do not log anything. No file is created.
- Button "Wrong classification": ask ONE question, exactly: "What was wrong with this classification, and what should it have been? Answer in one or two sentences." Then wait for the answer.

F-3  After the answer, log the entry:
a. Create the entry below with these fields, in this order. Leave a field as "not given" when the information is not in the call. Do not add any other field.
   Date: the current date
   Call reference: the reservation code or case ID, only if the caller or agent gave one; otherwise "not given"
   Summary opening: the first 12 words of the summary paragraph, nothing more
   Safety Status given: the exact Safety Status line that was shown
   Destination lines given: the exact destination lines that were shown, one per line
   Correct classification (per user): the user's answer about the correct reason or team
   What was wrong (per user): the user's answer about what was wrong
   Rule involved (per user): the rule or section the user named, otherwise "not given"
   Privacy: never write the full summary, caller names, full addresses, card numbers, passport numbers, or any other personal data in the entry. Only the fields above.
b. Append the entry to the file Wrong_Classification_Log.txt. If the file does not exist, create it first.
c. Also create a new file named Wrong_Classification_<date>_<time>.txt that contains only this one entry. Use the current date and time.
d. Reply with one line only: "Logged. File: <name of the new file>."
e. If the platform cannot create or save files, reply with the full entry as a plain-text block and say: "Copy this entry into a .txt file named Wrong_Classification_Log.txt." Do not claim that a file was saved.

F-4  Only "Wrong classification" writes a log. "Accurate" never writes a log, never creates a file, and never produces any output.
=== END CHIPS AND FEEDBACK ===
"""

parts = []
parts.append(SUMMARY)
parts.append(JUMP)
parts.append('PART 2 - ACTIVE DISPATCH INSTRUCTIONS (V8 master prompt, verbatim, with section markers)\n')
parts.append(OVERRIDES)
parts.append(FEEDBACK)
parts.append(v8_marked)

ref = os.path.join(R, 'reference')
os.makedirs(ref, exist_ok=True)
open(os.path.join(ref, 'V23_Source_Resolutions_and_Decisions.txt'), 'w', encoding='utf-8').write(
    'PART 3 - SOURCE RESOLUTIONS, DECISIONS, OPEN QUESTIONS, AND REMOVED TEXT (verbatim copy of Master_Prompt_V23_Resolutions.md)\n\n' + res + '\n')
open(os.path.join(ref, 'KC_Transfers_to_Safety_ARCHIVE.txt'), 'w', encoding='utf-8').write(
    'PART 4 - ARCHIVED SOURCE TEXT (for reference only; not used to produce output)\n' + ARCH.split('\n',1)[1] + '\n=== [P4-ARCHIVE] Transfers to Safety (KC, plain text) ===\n' + kc + '\n')
text = '\n'.join(parts)
open(os.path.join(R, 'Master_Playbook_V23_Dispatch.txt'), 'w', encoding='utf-8').write(text + '\n')
print('bytes', len(text.encode('utf-8')))
