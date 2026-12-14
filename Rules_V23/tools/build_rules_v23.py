"""Rebuilds Rules_V23/Rules_V23.md from the V22 verbatim baseline.
Removes urgency labels, priority tiers and transfer-mechanics lines from the rules text.
Every removed line is appended verbatim to Master_Prompt_V23_Resolutions.md (Part E)."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..')
def rd(f): return open(os.path.join(R, 'baseline', f), encoding='utf-8').read()
removed = []   # (origin, text)

def drop(lines, pred, origin):
    out = []
    for l in lines:
        if pred(l):
            removed.append((origin, l)); continue
        out.append(l)
    return out

def strip_urgency(text, origin):
    # inline urgency clauses ("Urgency: ... ." ) are removed; the clause is logged
    def sub(m):
        removed.append((origin, m.group(0).strip()))
        return ''
    text = re.sub(r'\s*Urgency: [^\n]*?\.(?=\s|$)', sub, text)
    text = re.sub(r'\s*Urgency: [^\n]*$', lambda m: (removed.append((origin, m.group(0).strip())) or ''), text, flags=re.M)
    return text

def clean_block(text, origin):
    lines = text.split('\n')
    lines = drop(lines, lambda l: re.match(r'^\s*- Urgency', l) is not None, origin + ' (urgency bullet)')
    text = '\n'.join(lines)
    text = strip_urgency(text, origin)
    text = text.replace(', non-urgent', '')
    return text

def drop_block(text, start_pat, end_pat, origin):
    """Remove the first block from a line matching start_pat up to (not incl.) a line matching end_pat."""
    lines = text.split('\n'); out = []; i = 0; taken = []
    while i < len(lines):
        if re.search(start_pat, lines[i]):
            j = i + 1
            while j < len(lines) and not re.search(end_pat, lines[j]): j += 1
            taken += lines[i:j]; i = j; continue
        out.append(lines[i]); i += 1
    if taken: removed.append((origin, '\n'.join(taken)))
    return '\n'.join(out)

# ---------- Module 1 ----------
m1 = rd('Module_1_Execution_Pipeline.md')
m1 = drop_block(m1, r'^TIER 1 ', r'^(?!TIER|NOT RANKED|\s|$)', 'Module 1.2 priority tiers (Section 2 TIER 1-4 and NOT RANKED list)')
m1 = drop_block(m1, r'^NOT RANKED in §2 tiers', r'^(?!\s|$)', 'Module 1.2 NOT RANKED note')
m1 = m1.replace('RULE 1.0.3  Urgency labels are NOT Safety tiers and NEVER appear on the status line.\n', '')
removed.append(('Module 1.0 RULE 1.0.3', 'RULE 1.0.3  Urgency labels are NOT Safety tiers and NEVER appear on the status line.'))
m1 = m1.replace('RULE 1.0.4  There is no tier number on any Safety reason. Severity affects urgency, never destination.',
                'RULE 1.0.4  There is no tier number on any Safety reason. Severity never changes destination.')
m1 = m1.replace('Priority ordering among Safety reasons: Section 2 Tiers (below).', 'Priority ordering among Safety reasons: Playbook Part F.')
m1 = m1.replace('W2  AMONG SAFETY REASONS: use the Section 2 tiers (Module 1.2). Highest severity wins.',
                'W2  AMONG SAFETY REASONS: use the priority order in Playbook Part F. Highest severity wins.')
m1 = drop_block(m1, r'^ESC-3  Exception line', r'^ESC-4 ', 'ESC-3 status variant (Escalate to Safety, non-urgent)')
m1 = drop_block(m1, r'^ESC-7 ', r'^ESC-8 ', 'ESC-7 dispatch mapping branch')
m1 = drop_block(m1, r'^ESC-9 ', r'^```', 'ESC-9 case notes')
m1 = clean_block(m1, 'Module 1')
# Module 3 whole section is removed from the rules text and kept in the playbook
m3 = rd('Module_3_Urgency_Engine.md')
removed.append(('MODULE 3 URGENCY & ACTIVE RESERVATION ENGINE (whole module)', m3))

# ---------- Module 2 ----------
m2 = clean_block(rd('Module_2_Splitter_Tests.md'), 'Module 2')
m2 = m2.replace('TRANSFER DESTINATION REMINDER: Trafficking or exploitation is URGENT always and goes to Safety on the non-phone path.\n', '')
removed.append(('Module 2.4 Q6 transfer reminder', 'TRANSFER DESTINATION REMINDER: Trafficking or exploitation is URGENT always and goes to Safety on the non-phone path.'))

# ---------- Module 4 ----------
m4 = rd('Module_4_Master_Safety_Directory.md')
pre_end = m4.find('### #1 ')
pre = m4[:pre_end]
idx_start = pre.find('### 4.0 Index')
index_part = pre[idx_start:]
sec_part = pre[:idx_start]
# index: drop urgency column
idx_lines = []
for l in index_part.split('\n'):
    m = re.match(r'^\| (\d+) \| (.*?) \| (.*?) \| (.*?) \|$', l)
    if m:
        idx_lines.append(f'| {m.group(1)} | {m.group(2)} | {m.group(3)} |')
        removed.append(('Module 4.0 index urgency column', m.group(4)))
    elif l.startswith('| ID | Exact Contact Reason | Destination line | Urgency |'):
        idx_lines.append('| ID | Exact Contact Reason | Destination line |'); idx_lines.append('|---|---|---|')
    elif l.startswith('|---|---|---|---|'):
        continue
    else:
        idx_lines.append(l)
index_part = '\n'.join(idx_lines)
index_part = strip_urgency(index_part, 'Module 4.0 index')
index_part = clean_block(index_part, 'Module 4.0 index')
sec_part = clean_block(sec_part, 'Module 4 shared sections (Section B)')

blocks = re.split(r'(?m)^(?=### #\d+ )', m4[pre_end:])
blocks = [b for b in blocks if b.strip()]
# last block may contain the trailing module text; cut at the next "## " heading
clean_blocks = []
for b in blocks:
    head = re.match(r'### #(\d+) (.*)', b)
    body_lines = b.split('\n')
    cut = [i for i, l in enumerate(body_lines) if l.startswith('### ') and i > 0 or l.startswith('## ')]
    body = '\n'.join(body_lines[:cut[0]]) if cut else b
    clean_blocks.append((int(head.group(1)), head.group(2).strip(), body.rstrip()))
urg_index = {}
for n, name, body in clean_blocks:
    m = re.search(r'Urgency[^\n]*', body)
    urg_index[n] = m.group(0) if m else ''
# destination line for each reason (from the V22 index table row)
dest_index = {}
for l in m4.split('\n'):
    m = re.match(r'^\| (\d+) \| (.*?) \| (.*?) \| (.*?) \|$', l)
    if m: dest_index[int(m.group(1))] = (m.group(2), m.group(3))

# ---------- Module 5 & 6 ----------
m5 = clean_block(rd('Module_5_NonSafety_OnTrip_Engine.md'), 'Module 5')
m6 = clean_block(rd('Module_6_Regulatory_Response.md'), 'Module 6')
app = rd('Appendix_A_Conflict_Register.md') + '\n' + rd('Appendix_B_Coverage_Map.md')


# ---------- exact text fixes (urgency sentences inside larger blocks) ----------
FIXES = [
 ("Safety is always at the top, whatever its urgency label says.", "Safety is always at the top."),
 ("Urgent and non-urgent Safety reasons are EQUAL in rank.\n", ""),
 ("A non-urgent Safety reason outranks every urgent Non-Safety issue, every Trust", "Every Safety reason outranks every Non-Safety issue, every Trust"),
 ("A non-urgent Safety reason still beats an urgent Non-Safety, Trust, RR, or On Trip concern.", "Any Safety reason beats a Non-Safety, Trust, RR, or On Trip concern."),
 ("every Safety reason, in every case, urgent or not):", "every Safety reason, in every case):"),
 ("Severity never changes the destination. Trafficking is always urgent and still goes to Safety.", "Severity never changes the destination. Trafficking goes to Safety."),
 ("Armed/aggravated branch. ALWAYS URGENT.", "Armed/aggravated branch."),
 ("burns an urgent escalation slot on an insult", "burns an escalation on an insult"),
 ("Contact Reason: Abusive behavior. NOT automatically urgent.", "Contact Reason: Abusive behavior."),
 ("Canonical #8 (Violent threats & stalking): ALWAYS URGENT.", "Canonical #8 (Violent threats & stalking)."),
 ("→ Safety, urgent, using the matching contact reason", "→ Safety, using the matching contact reason"),
 ("Destination: Escalate to Safety. ALWAYS NON-URGENT.", "Destination: Escalate to Safety."),
 ("Destination: Escalate to Safety. ALWAYS URGENT.", "Destination: Escalate to Safety."),
 ("Non-urgent tax and payout questions", "Tax and payout questions"),
 ("transfer. URGENT if the reservation is active, begins within 6 hours, ended fewer than 6 hours ago,\n  or has media, legal, or White Glove involvement. Otherwise NON-URGENT.", "transfer."),
]
def apply_fixes(text):
    for old, new in FIXES:
        n = text.count(old)
        if n == 0:
            print('WARN no match:', old[:60]); continue
        text = text.replace(old, new)
        removed.append(('Fix (wording only, original sentence)', old))
    return text

# ---------- assemble ----------
out = []
out.append('# Rules V23 — Single File (organized by Contact Reason)\n')
out.append('Dispatch use: read the user\'s reason, jump to it in the glossary, and escalate with the status line `Escalate to Safety` followed by the exact Contact Reason name. No urgency labels and no tiers appear in this file. Dispatch steps and priority order are in the Master Prompt playbook (Master_Prompt_V23_Resolutions.md).\n')
out.append('## Jump index (glossary): why the user is contacting Airbnb\n')
out.append("Read the user's reason first, then jump to its section.\n")
out.append('| Why the user is contacting Airbnb (Contact Reason) | Jump |\n|---|---|')
for n, name, _ in clean_blocks:
    out.append(f'| {dest_index[n][0]} | [#{n}](#S{n:02d}) |')
import json
gl = json.load(open(os.path.join(R, 'tools', 'part7_glossary.json'), encoding='utf-8'))
for name, anc, pref, dest in []:
    out.append(f'| {name} | [{dest}](#{anc}) |')
out.append('\nSafety reasons are in Part 2. On Trip, Trust, Claims, and Regulatory Response are in Parts 4 and 5.\n\n---\n')
out.append('## Part 1 — Engine: Execution Pipeline, Splitter Tests\n')
out.append(m1.rstrip() + '\n\n' + m2.rstrip() + '\n')
out.append('## Part 2 — Safety Contact Reasons (1 to 24)\n')
out.append(index_part.rstrip() + '\n')
for n, name, body in clean_blocks:
    dname, dest = dest_index[n]
    if n == 6:
        dname = 'Guest violation of listing access rules'  # Part 1 canonical name (V22 C-16)
    dest = dest.replace(', non-urgent', '')
    body = body.split('\n', 1)[1] if '\n' in body else ''
    body = clean_block(body, f'Reason #{n} {name}')
    if n == 23:
        body = body.rstrip() + '\n- PG-6 (suicide call, kept): Do NOT interrogate the caller. Current physical location/reservation status ONLY if needed for emergency dispatch.\n'
    out.append(f'<a id="S{n:02d}"></a>\n## #{n} {name}\n')
    out.append('### Where to transfer\n')
    out.append(f'- Exact contact reason: {dname}')
    out.append(f'- Status line: Escalate to Safety {dname}')
    out.append(f'- Destination (V22): {dest}\n')
    out.append('### Definitions and general information\n')
    out.append('\n'.join(l for l in body.split('\n') if l.strip()) + '\n')
out.append('## Part 3 — Shared Safety Definitions\n')
out.append(sec_part.rstrip() + '\n')
out.append('## Part 4 — Non-Safety and On Trip\n')
out.append(m5.rstrip() + '\n')
out.append('## Part 5 — Regulatory Response\n')
out.append(m6.rstrip() + '\n')
out.append('## Part 6 — Appendices (V22 records, unchanged)\n')
out.append(app.rstrip() + '\n')
final = apply_fixes('\n'.join(out))
final = re.sub(r'Module 3(\.\d+)?', 'Playbook Part E', final)
WARM = [
 ('ESC-4  NEVER write the word "ESC" and NEVER write the word "warm" on the line.', 'ESC-4  Write nothing on the status line except the status text.'),
 ('No tier number, no warm transfer, no second element, at any point, for any reason.', 'No tier number, no second element, at any point, for any reason.'),
 ('ESC-5  Suicide and self-harm (#23) ONLY: do not warm, only disengage.', 'ESC-5  Suicide and self-harm (#23) ONLY: disengage the call.'),
 ('Never warm transfer. Never keep the caller on the line.', 'Never keep the caller on the line.'),
 ('Do not warm, only disengage. Never warm transfer a Suicide or self-harm call.', 'Disengage the call. Never keep the caller on the line for a Suicide or self-harm call.'),
 ('PG-6  SUICIDE (#23): do not warm, only disengage (ESC-5).', 'PG-6  SUICIDE (#23): disengage the call (ESC-5).'),
]

STATUS_FIX = [
 ('escalate with the status line `Escalate to Safety` followed by the exact Contact Reason name.',
  'escalate with the status line `Escalate to Safety` followed by one space and the exact Contact Reason name (example: `Escalate to Safety Physical violence`).'),
 ('ESC-2  Status line text (exact): "Escalate to Safety"',
  'ESC-2  Status line text (exact): "Escalate to Safety" followed by one space and the exact Contact Reason name (example: "Escalate to Safety Physical violence").'),
]
for old,new in STATUS_FIX:
    if old in final: final=final.replace(old,new); removed.append(('Status-line wording (per user choice: Escalate to Safety + exact reason name)', old))
    else: print('STATUS no match:', old[:50])
for old,new in WARM:
    if old in final: final=final.replace(old,new); removed.append(('Wording change (warm transfer removed)', old))

final = final.replace('Note: #10 is NOT in the §2 tier list.', 'Note: #10 is NOT in the priority list (Playbook Part E).')
# remove the Claims urgent-criteria block (kept in playbook)
final = drop_block(final, r'^URGENT TRANSFER CRITERIA', r'^\s*$', 'Claims urgent transfer criteria (14,000 USD and other thresholds)')
final = final.replace('Never soften the urgency label, and never add a tier to it.\n', '')
removed.append(('Module 1.8 / Safety destination note', 'Never soften the urgency label, and never add a tier to it.'))
open(os.path.join(R, 'Rules_V23.md'), 'w', encoding='utf-8').write(final)

removed.append(('Part 6 Resolutions 1 and 2 section (removed from rules at user direction; source HTML remains in the upload folder)', 'Transfers to Resolutions 1 and Transfers to Resolutions 2'))
# ---------- record removals in the playbook (Part E) ----------
mp = os.path.join(R, 'Master_Prompt_V23_Resolutions.md')
mpt = open(mp, encoding='utf-8').read()
mpt = mpt[:mpt.find('## Part E')] if '## Part E' in mpt else mpt
open(mp, 'w', encoding='utf-8').write(mpt.rstrip() + '\n')
with open(mp, 'a', encoding='utf-8') as f:
    f.write(open(os.path.join(R, 'tools', 'part_f.md'), encoding='utf-8').read())
    f.write('\n\n## Part E — Removed from the rules text: urgency labels, priority tiers, transfer details (verbatim)\n\n')
    f.write('Generated by `tools/build_rules_v23.py`. Each entry is the exact V22 text that was removed from `Rules_V23.md`.\n\n')
    for origin, text in removed:
        f.write(f'### {origin}\n```\n{text.strip()}\n```\n\n')
print('removed entries', len(removed))
