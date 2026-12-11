#!/usr/bin/env python3
"""Apply a small, pinned Telegram-iOS integration patch without modifying git history."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = (HERE / "UPSTREAM_COMMIT").read_text().strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="Local Telegram-iOS checkout at the pinned commit")
    parser.add_argument("--check", action="store_true", help="Check all selected patches against the pinned base using a temporary index")
    args = parser.parse_args()
    checkout = args.checkout.expanduser().resolve()

    def git(*argv, env=None, quiet=False):
        return subprocess.run(
            ["git", "-C", str(checkout), *map(str, argv)],
            env=env, text=True, capture_output=quiet,
        )

    head = git("rev-parse", "HEAD", quiet=True)
    if head.returncode or head.stdout.strip() != BASE:
        parser.error(f"Checkout must be at {BASE}. Use a separate checkout; do not reset your work.")
    patches = [HERE / "patches/01-send-in-their-time.patch"]

    if args.check:
        with tempfile.TemporaryDirectory() as td:
            env = dict(os.environ, GIT_INDEX_FILE=str(Path(td) / "index"))
            git("read-tree", BASE, env=env).check_returncode()
            for patch in patches:
                git("apply", "--cached", "--check", patch, env=env).check_returncode()
                git("apply", "--cached", patch, env=env).check_returncode()
                print(f"OK: {patch.name}")
        print("Pinned source verified. The working tree was not changed.")
        return

    for patch in patches:
        # Reverse check recognizes an already applied patch on the clean base.
        if git("apply", "--reverse", "--check", patch, quiet=True).returncode == 0:
            print(f"Already applied: {patch.name}")
            continue
        check = git("apply", "--check", patch)
        if check.returncode:
            raise SystemExit(f"Cannot apply {patch.name}. Resolve conflicts manually; earlier applied patches are preserved.")
        git("apply", patch).check_returncode()
        print(f"Applied: {patch.name}")
    print("Done. Review the working-tree diff before building.")

if __name__ == "__main__":
    main()

