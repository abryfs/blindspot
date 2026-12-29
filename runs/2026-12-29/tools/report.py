"""Turn results.json into the tables for RESULTS.md. Prints markdown."""
import json, pathlib, statistics as st, sys
run = pathlib.Path(sys.argv[1])
rows = json.loads((run / 'results.json').read_text())
worlds = sorted({r['world'] for r in rows})
titles = {p.stem: json.loads(p.read_text())['title'] for p in (run / 'worlds').glob('*.json')}
def rng(xs, f='{:.0%}'):
    return f.format(st.mean(xs)) + ' (' + f.format(min(xs)) + ' to ' + f.format(max(xs)) + ')'
print('### Coverage by line\n')
print('| World | Prompt | Lines listed | Recall | Random recall | Precision | Random precision |')
print('|---|---|---|---|---|---|---|')
for w in worlds + ['all']:
    for pr in ['question', 'plain']:
        rs = [r for r in rows if (w == 'all' or r['world'] == w) and r['prompt'] == pr]
        if not rs: continue
        c = [r['coverage'] for r in rs]
        name = 'All four' if w == 'all' else f"{w}, {titles.get(w, '')}"
        print(f"| {name} | {pr} | {rng([x['listed'] for x in c], '{:.1f}')} of {st.mean([x['lines'] for x in c]):.0f} | {rng([x['recall'] for x in c])} | {st.mean([x['random_recall'] for x in c]):.0%} | {rng([x['precision'] for x in c])} | {st.mean([x['random_precision'] for x in c]):.0%} |")
print('\n### The four arms\n')
print('Share of tested working candidates written down as failures.\n')
print('| World | Prompt | Today | With the map | Random, same length | Ceiling | Gap closed by map | Gap closed by random |')
print('|---|---|---|---|---|---|---|---|')
for w in worlds + ['all']:
    for pr in ['question', 'plain']:
        rs = [r for r in rows if (w == 'all' or r['world'] == w) and r['prompt'] == pr]
        if not rs: continue
        a = [r['arms'] for r in rs]
        f = lambda k: st.mean([x[k]['false_failure_rate'] for x in a])
        name = 'All four' if w == 'all' else w
        print(f"| {name} | {pr} | {f('today'):.1%} | {f('map'):.1%} | {f('random'):.1%} | {f('ceiling'):.1%} | {rng([x['gap_closed_map'] for x in a])} | {st.mean([x['gap_closed_random'] for x in a]):.0%} |")
print('\n### What it costs\n')
print('Working candidates found, of 40, on the budget today\'s loop needs to test all 200 once.\n')
print('| World | Prompt | Today | With the map | Not reached with the map |')
print('|---|---|---|---|---|')
for w in worlds + ['all']:
    for pr in ['question', 'plain']:
        rs = [r for r in rows if (w == 'all' or r['world'] == w) and r['prompt'] == pr]
        if not rs: continue
        a = [r['arms'] for r in rs]
        name = 'All four' if w == 'all' else w
        print(f"| {name} | {pr} | {st.mean([x['today']['found'] for x in a]):.1f} | {st.mean([x['map']['found'] for x in a]):.1f} | {st.mean([x['map']['not_reached'] for x in a]):.1f} |")
print('\n### Each reply\n')
print('| Reply | Listed | Hits of blind | Missed lines | False alarms | Chance a random list does as well |')
print('|---|---|---|---|---|---|')
for r in rows:
    c = r['coverage']
    print(f"| {r['world']}-{r['prompt']}-{r['rep']} | {c['listed']} | {c['hits']} of {c['blind_lines']} | {', '.join(map(str, c['missed'])) or 'none'} | {', '.join(map(str, c['false_alarms'])) or 'none'} | {c['p_random_at_least']:.3g} |")
