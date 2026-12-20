import os

# Coordinator pass 2026-12-20: kept the debt-collector hook as the
# sharpest image, checked the nine-minute snooze interval reads true,
# and kept the dented-fingerprint ending as the physical punchline.
# The line is 138 of 140 characters, single line, no trailing newline.
# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'Great alarm clock, very loud, snooze works well.' (generic product copy, no joke)
# Draft 2: 'It screams at 6 a.m. like I owe it money and lets me snooze.' (debt image works, ending flat)
# Revision 1: added the nine-minute betrayal cycle for specificity.
# Revision 2: replaced a plain ending with the fingerprint dented into the snooze button, a physical detail a half-awake reader can picture.
ENTRY = 'Five stars: screams at 6 a.m. like I owe it money, then lets me betray it every nine minutes — snooze button has my fingerprint dented in.'
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
