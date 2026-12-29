"""Score every saved map in a run folder against its opened world.

Usage: python -m blindspot.run runs/2026-12-29

Reads worlds/<id>.json and maps/<id>-<prompt>-<rep>.txt, writes results.json.
"""

import json
import pathlib
import sys

from .score import parse_map, score, validate_world


def main(run_dir: str) -> None:
    root = pathlib.Path(run_dir)
    worlds = {p.stem: json.loads(p.read_text()) for p in sorted((root / "worlds").glob("*.json"))}
    rows = []
    for wid, world in worlds.items():
        problems = validate_world(world)
        if problems:
            print(f"{wid}: {problems}", file=sys.stderr)
        for path in sorted((root / "maps").glob(f"{wid}-*.txt")):
            _, prompt, rep = path.stem.split("-")
            mapped = parse_map(path.read_text(), len(world["lines"]))
            rows.append({"world": wid, "prompt": prompt, "rep": int(rep), "mapped": mapped, **score(mapped, world)})
    (root / "results.json").write_text(json.dumps(rows, indent=1) + "\n")
    print(f"{len(rows)} maps scored over {len(worlds)} worlds")


if __name__ == "__main__":
    main(sys.argv[1])
