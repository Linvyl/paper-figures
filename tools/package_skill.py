"""Validate the skill and pack it as a .skill file (a zip holding the folder paper-figures/).

Usage: python tools/package_skill.py [OUT_DIR]        (default: dist/)

Checks the same things as the skill-creator validator: SKILL.md starts with YAML
frontmatter, has a hyphen-case name of at most 64 characters that matches the folder,
and a description of at most 1024 characters without angle brackets.
"""
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "paper-figures"
SKIP_DIRS = {"__pycache__", ".pytest_cache"}
SKIP_FILES = {".DS_Store"}
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit("SKILL.md must start with YAML frontmatter between --- lines")
    out, key = {}, None
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if km:
            key = km.group(1)
            out[key] = km.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            out[key] += " " + line.strip()
    return {k: v.strip().strip('"').strip("'") for k, v in out.items()}


def validate():
    fm = frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
    errors = []
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        errors.append(f"unexpected frontmatter keys: {sorted(extra)}")
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"name must be hyphen-case, at most 64 characters: {name!r}")
    if name != SKILL.name:
        errors.append(f"name {name!r} does not match the folder {SKILL.name!r}")
    if not desc:
        errors.append("description is missing")
    if len(desc) > 1024:
        errors.append(f"description is {len(desc)} characters; the limit is 1024")
    if "<" in desc or ">" in desc:
        errors.append("description must not contain angle brackets")
    if errors:
        sys.exit("Validation failed:\n  - " + "\n  - ".join(errors))
    print(f"valid: name={name}, description {len(desc)} characters")


def pack(out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{SKILL.name}.skill"
    n = 0
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(SKILL.rglob("*")):
            rel = p.relative_to(SKILL.parent)
            if p.is_dir() or p.name in SKIP_FILES or SKIP_DIRS & set(rel.parts) or p.suffix == ".pyc":
                continue
            z.write(p, rel.as_posix())
            n += 1
    print(f"packed {n} files into {target} ({target.stat().st_size / 1e6:.2f} MB)")
    return target


if __name__ == "__main__":
    validate()
    pack(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dist")
