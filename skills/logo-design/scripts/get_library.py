#!/usr/bin/env python3
"""Download the optional reference library for the logo-design skill.

1,432 real logos with their classifications, used to study a category's conventions and check a new mark
is not an existing one. They are trademarks of their owners: study only, never copy or trace.
basivo-studio does not ship them; this fetches them once from the original project
(github.com/kaankiziltug/logo-design-skill, at the reviewed commit) into ~/.basivo-studio/logo-library.

    python3 get_library.py          # download (skips if already there)
    python3 get_library.py --force  # download again
"""
import os
import shutil
import subprocess
import sys
import tempfile

import svglib  # noqa

REPO = "https://github.com/kaankiziltug/logo-design-skill.git"
COMMIT = "e9eaddc07895575253d6663320354a708f53e955"  # pinned: the version reviewed when this skill was added
SUB = "skills/logo-design/assets/library"


def main():
    dest = svglib.USER_LIBRARY_DIR
    if os.path.exists(os.path.join(dest, "catalog.json")) and "--force" not in sys.argv:
        print(f"Library already downloaded: {dest}")
        return
    if not shutil.which("git"):
        sys.exit("git is needed to download the library")
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "src")
        git = lambda *a, cwd=src: subprocess.run(["git", *a], cwd=cwd, check=True)  # noqa: E731
        git("clone", "--quiet", "--filter=blob:none", "--no-checkout", REPO, src, cwd=tmp)
        git("sparse-checkout", "set", SUB)
        git("checkout", "--quiet", COMMIT)
        if os.path.exists(dest):
            shutil.rmtree(dest)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copytree(os.path.join(src, SUB), dest)
    count = len(os.listdir(os.path.join(dest, "svg")))
    print(f"Downloaded {count} reference logos to {dest}. They are trademarks of their owners: study only.")


if __name__ == "__main__":
    main()
