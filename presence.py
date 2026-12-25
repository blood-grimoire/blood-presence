#!/usr/bin/env python3
"""Blood Presence — the host. Owns the file access; the Blood binary reads stance.

    presence.py scan <file.blood>     print the stance card (binary's verdict)
    presence.py verify <file.blood>   recompute the stance in Python; both must agree
    presence.py court                 scan every cast spell's main.blood in the org
"""
import re
import subprocess
import sys
from pathlib import Path

BIN = Path(__file__).with_name("blood_presence")
CH = Path(__file__).parent.parent
CAST = ["mark-of-blood", "scent-of-blood", "bloodworms", "blood-strike",
        "heart-strike", "blood-tap", "vampiric-blood", "blood-boil", "blood-presence"]


def py_presence(src: str) -> str:
    body = src.split("\ntest ", 1)[0]
    services = sorted(s for s in set(re.findall(r"std\.sys\.([A-Za-z0-9_]+)", body)) if s != "IoError")
    csv = ",".join(services)
    h = 14695981039346656037
    for byte in csv.encode():
        h = ((h ^ byte) * 1099511628211) % (1 << 64)
    if not services:
        cls = "pure"
    elif "Net" in services:
        cls = "open"
    elif all(s in ("Stdio", "Host") for s in services):
        cls = "stdio"
    else:
        cls = "io"
    flags = []
    if "Net" in services and "Fs" in services:
        flags.append("net_with_fs")
    if "Net" in services and "Env" in services:
        flags.append("net_with_env")
    stance = "STANCE clean" if not flags else "STANCE flagged " + ",".join(flags)
    return f"PRESENCE services={csv or 'none'} class={cls} digest={h}\n{stance}"


def blood_presence(src: str) -> str:
    proc = subprocess.run([str(BIN)], input=src.encode(), capture_output=True)
    return proc.stdout.decode().rstrip("\n")


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "scan":
        src = Path(sys.argv[2]).read_text()
        print(blood_presence(src))
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "verify":
        src = Path(sys.argv[2]).read_text()
        a, b = blood_presence(src), py_presence(src)
        print("AGREE" if a == b else f"DISAGREE\nblood: {a}\npython: {b}")
        return 0 if a == b else 3
    if len(sys.argv) == 2 and sys.argv[1] == "court":
        bad = 0
        for slug in CAST:
            root = Path.home() / "workspace/grimoire-public/mark-of-blood" if slug == "mark-of-blood" else CH / slug
            src = (root / "main.blood").read_text()
            card = blood_presence(src)
            first = card.splitlines()[0]
            print(f"{slug:16} {first}")
            if py_presence(src) != card:
                bad += 1
        print("court cross-check:", "AGREE on all" if bad == 0 else f"{bad} DISAGREE")
        return 0 if bad == 0 else 3
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main())
