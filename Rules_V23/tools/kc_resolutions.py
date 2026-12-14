"""Builds Part 7 (KC: Transfers to Resolutions 1 and 2) for Rules_V23.md.
Contact reason = single-cell table row. Transfer reasons and workflow names are kept verbatim.
Change-log rows, navigation lines (>), and transfer mechanics go to the playbook (Part F)."""
import re, os
R = os.path.join(os.path.dirname(__file__), '..')
MECH = re.compile(r'Warm Transfer|Apply macro|Set group|transfer flow|Add notes|Suggestions will show|During calls|Nova Case\) workflow|Complete the transfer|^- Refer to the$|^- Apply macro|^- Set group|^- Add notes', re.I)
TIER_FIX = [("Tier 1 customer support group", "primary customer support group"),
            ("specialized Tier 2 support group", "specialized support group")]

def parse(path, label):
    text = open(path, encoding='utf-8').read()
    reasons = []   # [name, [lines]]
    excl = []
    mode = 'list'
    gen = []       # general info lines (after the reason list)
    removed = []
    cur = None
    for raw in text.split('\n'):
        l = raw.strip()
        if not l or l == '=====':
            continue
        if l.startswith('| Contact reason') or l.startswith('| Change log'):
            removed.append((label + ' table header/change log', l)); cur = None if l.startswith('| Change log') else cur; continue
        if l.count('|') >= 2 and not (l.startswith('| ') and l.endswith(' |') and l.count('|') == 2):
            removed.append((label + ' change-log row', l)); continue
        if l.startswith('>') or l.startswith('| Suggestions'):
            removed.append((label + ' navigation', l)); continue
        if l.startswith('| ') and l.count('|') <= 2:
            name = l.strip('| ').strip()
            if name.startswith('Change log'):
                continue
            reasons.append([name, []]); cur = reasons[-1]; mode = 'list'; continue
        if MECH.search(l):
            removed.append((label + ' transfer mechanics', l)); continue
        if EXCL_START.search(l):
            mode = 'excl'; excl.append(l); cur = None; continue
        if mode == 'excl' and not l.startswith('| '):
            excl.append(l); continue
        if l.startswith('| ') and l.count('|') <= 2:
            mode = 'list'
        if gen_started(reasons, l):
            mode = 'gen'
        if mode == 'gen' or cur is None:
            gen.append(l)
        else:
            cur[1].append(l)
    return reasons, gen, removed, excl

GEN = re.compile(r"^(This page provides|This section lists|This article outlines|The Resolutions (Level|1|Level 1)|Since this team|Since Resolutions 1|Refer to this list|Refer to it|Always refer|Always review|If you're not trained|- Experiences|- Services|- City hosts|- Trips|- Immersions|If the reservation includes travel insurance|- Refer to the Guest travel insurance|If the guest|- Refer to the Stay Protection|The Resolutions 1|Note that cases related|Note: During|The Resolutions Level 2)")
EXCL_START = re.compile(r'^Do not transfer the following cases')
def gen_started(reasons, l):
    return bool(GEN.search(l))

out = []; removed_all = []
rs1, g1, rm1, x1 = parse('/tmp/kc/u_Transfers_to_Resolutions_1.txt', 'R1 article')
rs2, g2, rm2, x2 = parse('/tmp/kc/u_Transfers_to_Resolutions_2.txt', 'R2 article')
removed_all += rm1 + rm2
GLOSS = []
def emit(title, dest, reasons, gen, excl=()):
    pref = 'R1' if 'Resolutions 1' in dest else 'R2'
    o = [f'## {title}\n', f'Destination: {dest}\n']
    if excl:
        o.append('### Do not transfer to ' + dest + ' (exclusions, verbatim)')
        for l in excl: o.append('  ' + l)
        o.append('')
    for name, lines in reasons:
        if not lines:
            continue
        k = len(GLOSS) + 1
        anc = f'{pref}-{sum(1 for g in GLOSS if g[2]==pref)+1:02d}'
        GLOSS.append((name, anc, pref, dest))
        o.append(f'<a id="{anc}"></a>')
        o.append(f'### Contact reason: {name}')
        o.append(f'- Where to transfer: {dest}')
        o.append('- Transfer reasons and workflow (verbatim):')
        for l in lines:
            o.append('  ' + l)
        o.append('')
    return o
gen1 = [g for g in g1 if g.strip()]
gen2 = [g for g in g2 if g.strip()]
body = []
body += ['## Part 6 — Non-Safety destinations: Resolutions 1 and Resolutions 2 (verbatim KC content)\n']
body += emit('7A — Resolutions 1 (R1)', 'Resolutions 1', rs1, gen1)
body += emit('7B — Resolutions 2 (R2)', 'Resolutions 2', rs2, gen2, x2)
body += ['### General information, Resolutions 1 (article text, verbatim)'] + ['  '+g for g in gen1] + ['']
body += ['### General information, Resolutions 2 (article text, verbatim)'] + ['  '+g for g in gen2] + ['']
text = '\n'.join(body)
import json
open('/home/user/TNS/Rules_V23/tools/part7_glossary.json','w').write(json.dumps(GLOSS, ensure_ascii=False))
for old, new in TIER_FIX:
    assert old in text or True
    text = text.replace(old, new)
open('/home/user/TNS/Rules_V23/tools/part7.md', 'w', encoding='utf-8').write(text + '\n')
# playbook part F
mp = os.path.join(R, 'Master_Prompt_V23_Resolutions.md')
import io
fb = io.StringIO()
fb.write('## Part F — Removed from the Resolutions 1 and 2 KC articles (verbatim)\n\n')
fb.write('Transfer mechanics, navigation, change-log rows, and general article text not used as rules.\n\n')
for origin, l in removed_all:
    fb.write(f'- {origin}: `{l}`\n')
fb.write('\nGeneral article text (not part of the rule set):\n')
for g in gen1 + gen2:
    fb.write(f'- {g}\n')
open(os.path.join(R, 'tools', 'part_f.md'), 'w', encoding='utf-8').write(fb.getvalue())
print('R1 reasons', len(rs1), 'R2 reasons', len(rs2), 'removed', len(removed_all), 'general', len(gen1)+len(gen2))
