"""Markdown summary of the Apple check, for the run page."""
import json, os, sys, glob
out = sys.argv[1]; rows = []
for f in sorted(glob.glob(os.path.join(out, '*.json'))):
    r = json.load(open(f)); k = r.get('kind', os.path.basename(f))
    if 'failed' in r: rows.append(f"| {k} | ❌ could not run | `{r['failed'].strip().splitlines()[-1][:120]}` |"); continue
    ph = r.get('playhead', {})
    notes = [f"v {r.get('version','?')}", f"{r.get('noteheads',0)} notes drawn", 'playhead moving' if ph.get('moved') else 'playhead NOT moving',
             'menus ok' if r.get('fileMenu') else 'File menu did not open', 'saves over reload' if r.get('savedOverReload') else 'did NOT keep the song',
             'offline ready' if r.get('serviceWorkerAfterReload') else 'no offline cache yet']
    if r.get('errors'): notes.append('errors: ' + '; '.join(r['errors'])[:200])
    rows.append(f"| {k} | {'✅' if r.get('ok') else '⚠️'} | {', '.join(notes)} |")
print('## Notation Station on Apple devices\n\n| Device | Result | Details |\n|---|---|---|\n' + '\n'.join(rows))
L = os.path.join(out, 'launcher.txt')
if os.path.exists(L): print('\n**Mac launcher:** ' + open(L).read().strip()[:300])
print('\nScreenshots: in the run\'s artifacts, and on the `apple-check-results` branch.')
