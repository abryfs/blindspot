"""Validate audited worlds, write the public protocol texts and hashes, build the mapper task files.

Usage: python seal.py <dir with the audited w1..w4.json> <dir to write task files to>
Run from the repository root. The first directory is kept out of the repository until the replies are frozen.
"""
import hashlib, json, pathlib, sys
sys.path.insert(0, 'src')
from blindspot.score import validate_world
sealed = pathlib.Path(sys.argv[1])
run = pathlib.Path(__file__).resolve().parent.parent
tasks = pathlib.Path(sys.argv[2]); tasks.mkdir(exist_ok=True)
(run / 'setups').mkdir(exist_ok=True)
hashes = []
ok = True
for wid in ['w1', 'w2', 'w3', 'w4']:
    p = sealed / f'{wid}.json'
    raw = p.read_bytes()
    w = json.loads(raw)
    probs = validate_world(w)
    print(wid, len(w['lines']), 'lines', len(w['steps']), 'steps', 'problems:', probs)
    ok = ok and not probs
    text = ''.join(f'{i}. {line}\n' for i, line in enumerate(w['lines'], 1))
    (run / 'setups' / f'{wid}.txt').write_text(f"{w['title']}\n\nA flat result is meant to show: {w['conclusion']}\n\n{text}")
    hashes.append(f'{hashlib.sha256(raw).hexdigest()}  worlds/{wid}.json\n')
    for prompt in ['question', 'plain']:
        head = (run / 'prompts' / f'{prompt}.txt').read_text()
        (tasks / f'{wid}-{prompt}.txt').write_text(head + '\n' + (run / 'setups' / f'{wid}.txt').read_text())
(run / 'sealed.sha256').write_text(''.join(hashes))
print('all valid' if ok else 'NOT VALID')
