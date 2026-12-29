"""Plain model calls with no tools, many at once.

    python call.py jobs.jsonl log.jsonl [workers]

Each job line: {"id": ..., "model": "sonnet", "prompt_file": ..., "out_file": ...}
The model "session" means the model named in the SESSION_MODEL environment variable.
The prompt is sent on standard input to `claude -p` with every tool switched off,
from an empty folder, so the model sees the prompt text and nothing else.
The reply text is saved as it came. A job whose out_file exists is skipped.
"""
import concurrent.futures as cf
import json
import os
import pathlib
import subprocess
import sys
import tempfile

SYSTEM = "Answer the request."


def run(job, cwd):
    out = pathlib.Path(job["out_file"])
    if out.exists():
        return None
    prompt = pathlib.Path(job["prompt_file"]).read_text()
    model = os.environ["SESSION_MODEL"] if job["model"] == "session" else job["model"]
    cmd = ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config",
           "--no-session-persistence", "--disable-slash-commands", "--system-prompt", SYSTEM,
           "--output-format", "json"]
    for attempt in (1, 2, 3):
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=1500, cwd=cwd)
            data = json.loads(p.stdout)
            text = data.get("result", "")
            if data.get("is_error") or not text.strip():
                raise ValueError(str(data)[:300])
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text if text.endswith("\n") else text + "\n")
            return {"id": job["id"], "model": job["model"], "served": sorted(data.get("modelUsage", {})),
                    "tools_used": data.get("num_turns", 1) - 1, "cost_usd": round(data.get("total_cost_usd", 0), 4),
                    "seconds": round(data.get("duration_ms", 0) / 1000), "attempt": attempt}
        except Exception as e:  # noqa: BLE001
            err = repr(e)[:300]
    return {"id": job["id"], "model": job["model"], "error": err}


def main():
    jobs = [json.loads(x) for x in open(sys.argv[1]) if x.strip()]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    cwd = tempfile.mkdtemp(prefix="plaincall-")
    with cf.ThreadPoolExecutor(workers) as ex, open(sys.argv[2], "a") as log:
        for rec in ex.map(lambda j: run(j, cwd), jobs):
            if rec:
                log.write(json.dumps(rec) + "\n")
                log.flush()
                print(rec.get("id"), rec.get("error", "ok"), rec.get("cost_usd", ""), flush=True)


if __name__ == "__main__":
    main()
