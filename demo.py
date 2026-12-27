"""Replay one failure with the real checker and a disposable copy of the fixtures."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CHECKER = ROOT / "task-checklist/scripts/check.py"
INPUTS = ["ledger.json", "result.txt"]
ERROR = "T1 evidence 1: empty or changed"


def run(folder, expected):
    result = subprocess.run(
        [sys.executable, "-B", str(CHECKER), str(folder / "ledger.json")],
        capture_output=True, timeout=30, check=False,
    )
    report = json.loads(result.stdout)
    status = "FAIL" if expected else "PASS"
    if (result.returncode != expected or report["status"] != status
            or report["errors"] != ([ERROR] if expected else [])):
        raise ValueError
    print(f"    {status}  (checker exit {result.returncode})")
    return report


def replay(folder):
    for name in INPUTS:
        source = ROOT / "examples" / name
        if source.is_symlink() or not source.is_file():
            raise ValueError
        (folder / name).write_bytes(source.read_bytes())

    target = folder / "result.txt"
    original = target.read_bytes()
    old, new = b'Total: 42', b'Total: 41'
    if original.count(old) != 1:
        raise ValueError

    print("1. Original sample | T1 | result.txt contains Total: 42")
    run(folder, 0)
    print("2. Intentional error in a copy | result.txt | 42 -> 41, ledger unchanged")
    target.write_bytes(original.replace(old, new))
    run(folder, 1)
    print("    " + ERROR)
    print("    Compare the file with the original requirement before accepting it.")
    print("3. Restore the original sample bytes in the copy")
    target.write_bytes(original)
    run(folder, 0)


def main():
    try:
        with tempfile.TemporaryDirectory(prefix="sample-") as scratch:
            replay(Path(scratch))
    except (OSError, ValueError, KeyError, TypeError, StopIteration, subprocess.SubprocessError):
        print("Demo stopped. Check Python, the checker and the original examples.", file=sys.stderr)
        return 2
    print("Demo OK. The middle failure was expected. Source files were left untouched.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
