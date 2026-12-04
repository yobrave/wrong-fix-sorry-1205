# Wrong-fix apology sender for make.fun bounty u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.
# Gate rules: entry.txt is exactly one non-blank line of at most 200 characters.
# The program re-checks that here and writes the apology into $MAKEFUN_OUTPUT_DIR.

import json
import os

MAX_CHARS = 200
TARGET = "u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16"


def read_apology():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def judge_gate(apology):
    ok = True
    why = []
    if len(apology) > MAX_CHARS:
        ok = False
        why.append("too long")
    if len(apology) == 0:
        ok = False
        why.append("empty line")
    if "\n" in apology:
        ok = False
        why.append("newline found")
    return {"gate": "pass" if ok else "block", "chars": len(apology), "notes": why}


def send_out(apology):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(apology + "\n")
    return out


def main():
    text = read_apology()
    report = judge_gate(text)
    report["competition"] = TARGET
    if report["gate"] == "pass":
        report["sent_to"] = send_out(text)
    print(json.dumps(report))
    return 0 if report["gate"] == "pass" else 1


raise SystemExit(main())
