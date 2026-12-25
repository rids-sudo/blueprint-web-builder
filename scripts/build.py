#!/usr/bin/env python3
"""Keep the skill copies, version numbers, and ZIP files in sync.

Usage:
  python3 scripts/build.py --check            check only, change nothing
  python3 scripts/build.py                    copy SKILL.md, rebuild ZIPs, then check
  python3 scripts/build.py --version 0.1.4    set the new version, then copy, rebuild, and check
"""

import argparse
import filecmp
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = "skills/blueprint-web-builder"

SOURCE = ROOT / "claude" / SKILL_DIR / "SKILL.md"
COPIES = [
    ROOT / "chatgpt" / SKILL_DIR / "SKILL.md",
    ROOT / "gemini" / "SKILL.md",
]
CLAUDE_PLUGIN = ROOT / "claude" / ".claude-plugin" / "plugin.json"
CHATGPT_PLUGIN = ROOT / "chatgpt" / "plugin.json"
CLAUDE_LOGO = ROOT / "claude" / "logo.png"
CLAUDE_ZIP = ROOT / "claude" / "blueprint-web-builder-claude.zip"
CHATGPT_ZIP = ROOT / "chatgpt" / "blueprint-web-builder-chatgpt.zip"
VERSION_FILE = ROOT / "VERSION"

# Matches only the version value, for example: "version": "0.1.3"
VERSION = re.compile(r'("version": ")([^"]+)(")')


def rel(path):
    return path.relative_to(ROOT).as_posix()


def read_version(path):
    found = VERSION.findall(path.read_text(encoding="utf-8"))
    if len(found) != 1:
        sys.exit(f"{rel(path)}: expected one version line, found {len(found)}")
    return found[0][1]


def read_version_file():
    value = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", value):
        sys.exit(f"{rel(VERSION_FILE)} must hold one version like 0.1.3, found {value!r}")
    return value


def set_version(path, new_version):
    text = path.read_text(encoding="utf-8")
    text, count = VERSION.subn(lambda m: m.group(1) + new_version + m.group(3), text)
    if count != 1:
        sys.exit(f"{rel(path)}: expected one version line, found {count}; nothing written")
    path.write_text(text, encoding="utf-8")
    print(f"Set version {new_version} in {rel(path)}")


def build_zips():
    with zipfile.ZipFile(CLAUDE_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(CLAUDE_PLUGIN, arcname=".claude-plugin/plugin.json")
        zf.write(CLAUDE_LOGO, arcname="logo.png")
        zf.write(SOURCE, arcname=f"{SKILL_DIR}/SKILL.md")
    with zipfile.ZipFile(CHATGPT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(CHATGPT_PLUGIN, arcname="plugin.json")
        zf.write(CHATGPT_PLUGIN.parent / "skills", arcname="skills")
        zf.write(CHATGPT_PLUGIN.parent / SKILL_DIR, arcname=SKILL_DIR)
        zf.write(COPIES[0], arcname=f"{SKILL_DIR}/SKILL.md")
    print("Rebuilt both ZIP files")


def zip_problems(zip_path, expected):
    if not zip_path.exists():
        return [f"{rel(zip_path)} is missing"]
    problems = []
    with zipfile.ZipFile(zip_path) as zf:
        names = set(zf.namelist())
        for arcname, source in expected.items():
            if arcname not in names:
                problems.append(f"{rel(zip_path)} has no {arcname}")
            elif zf.read(arcname) != source.read_bytes():
                problems.append(f"{rel(zip_path)}: {arcname} differs from {rel(source)}")
    return problems


def check():
    problems = []
    for copy in COPIES:
        if not filecmp.cmp(SOURCE, copy, shallow=False):
            problems.append(f"{rel(copy)} differs from {rel(SOURCE)}")
    expected = read_version_file()
    for path in (CLAUDE_PLUGIN, CHATGPT_PLUGIN):
        found = read_version(path)
        if found != expected:
            problems.append(f"{rel(path)} says {found}, but VERSION says {expected}")
    problems += zip_problems(CLAUDE_ZIP, {
        ".claude-plugin/plugin.json": CLAUDE_PLUGIN,
        "logo.png": CLAUDE_LOGO,
        f"{SKILL_DIR}/SKILL.md": SOURCE,
    })
    problems += zip_problems(CHATGPT_ZIP, {
        "plugin.json": CHATGPT_PLUGIN,
        f"{SKILL_DIR}/SKILL.md": SOURCE,
    })
    return problems, expected


def main():
    parser = argparse.ArgumentParser(description="Keep the skill copies, versions, and ZIP files in sync.")
    parser.add_argument("--check", action="store_true", help="check only; change nothing")
    parser.add_argument("--version", help="new version for VERSION and both plugin.json files, for example 0.1.4")
    args = parser.parse_args()

    if not args.check:
        if args.version:
            if not re.fullmatch(r"\d+\.\d+\.\d+", args.version):
                sys.exit("--version must look like 0.1.4")
            set_version(CLAUDE_PLUGIN, args.version)
            set_version(CHATGPT_PLUGIN, args.version)
            VERSION_FILE.write_text(args.version + "\n", encoding="utf-8")
            print(f"Set version {args.version} in {rel(VERSION_FILE)}")
        for copy in COPIES:
            shutil.copyfile(SOURCE, copy)
            print(f"Copied {rel(SOURCE)} to {rel(copy)}")
        build_zips()

    problems, version = check()
    if problems:
        print("CHECK FAILED:")
        for problem in problems:
            print("  -", problem)
        sys.exit(1)
    print(f"All checks passed (version {version}).")


if __name__ == "__main__":
    main()
