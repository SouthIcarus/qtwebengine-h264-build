"""swap.py ENGINE_DIR [--site PYSIDE6_DIR] - put the built engine files into a PySide6 install.

Only files that PySide6 already has are replaced (same names), so nothing new or unknown is added. The SHA-256 of every
file is checked against SHA256SUMS.txt from the build first. Use --backup DIR to copy the originals away first.
"""
import argparse
import hashlib
import shutil
import sys
from pathlib import Path


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("engine", type=Path)
    ap.add_argument("--site", type=Path, default=None)
    ap.add_argument("--backup", type=Path, default=None)
    a = ap.parse_args(argv)
    site = a.site
    if site is None:
        import PySide6
        site = Path(PySide6.__file__).parent
    sums = {}
    for line in (a.engine / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, name = line.split("  ", 1)
            sums[name.replace("\\", "/")] = h
    plan = []
    for name, h in sums.items():
        src = a.engine / name
        if name == "config.summary":
            continue
        if sha(src) != h:
            sys.exit(f"SHA-256 mismatch: {name}")
        dst = site / name
        if not dst.exists():
            sys.exit(f"PySide6 has no {name}: refusing to add unknown files")
        plan.append((src, dst, name))
    if a.backup:
        for _src, dst, name in plan:
            b = a.backup / name
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dst, b)
        print(f"originals copied to {a.backup}")
    for src, dst, _name in plan:
        shutil.copy2(src, dst)
    print(f"replaced {len(plan)} files in {site}")


if __name__ == "__main__":
    main()
