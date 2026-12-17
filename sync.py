#!/usr/bin/env python3
"""
Copies the libpq bindings and the pgpyt pytest framework out of a PostgreSQL
checkout into this repository's two packages.

The PostgreSQL tree is the source of truth: never edit the files under
libpq/src/ or pgpyt/src/ by hand, change them in the tree and re-sync.

Files are read from a git ref rather than the working tree, so that
uncommitted experiments in the checkout don't end up in a release, and so
SYNCED_FROM can name exactly what was published.

Usage: ./sync.py /path/to/postgres [--ref HEAD]
"""

from __future__ import annotations

import argparse
import pathlib
import shutil
import subprocess

PACKAGES = ["libpq", "pgpyt"]
TREE_DIR = "src/test/pytest"
REPO = pathlib.Path(__file__).resolve().parent


def git(checkout: pathlib.Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(checkout), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def sync_package(checkout: pathlib.Path, commit: str, pkg: str) -> None:
    dest = REPO / pkg / "src" / pkg
    # Start from scratch, so files deleted in the tree disappear here too.
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    names = git(checkout, "ls-tree", "--name-only", f"{commit}:{TREE_DIR}/{pkg}")
    for name in names.splitlines():
        if name.endswith(".py"):
            text = git(checkout, "show", f"{commit}:{TREE_DIR}/{pkg}/{name}")
            (dest / name).write_text(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("checkout", type=pathlib.Path)
    parser.add_argument("--ref", default="HEAD")
    args = parser.parse_args()

    commit = git(args.checkout, "rev-parse", args.ref).strip()
    license_text = git(args.checkout, "show", f"{commit}:COPYRIGHT")

    for pkg in PACKAGES:
        sync_package(args.checkout, commit, pkg)
        (REPO / pkg / "LICENSE").write_text(license_text)

    # Copied whole rather than adapted, so the tree stays the only place the
    # documentation is written; pgpyt/README.md points out which sections
    # are specific to the PostgreSQL tree.
    guide = git(args.checkout, "show", f"{commit}:{TREE_DIR}/README")
    (REPO / "pgpyt" / "GUIDE.txt").write_text(guide)

    (REPO / "SYNCED_FROM").write_text(f"{commit}\n")
    print(f"synced from {commit}")


if __name__ == "__main__":
    main()
