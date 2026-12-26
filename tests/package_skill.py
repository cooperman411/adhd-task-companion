"""Check the skill layout and optionally build its installable archive."""

import argparse
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "adhd-task-companion"
SKILL_FILES = (
    "SKILL.md",
    "LICENSE",
    "NOTICE.md",
    "assets/task-list.md",
    "references/onboarding.md",
    "references/workflows.md",
    "references/task-source.md",
    "references/morning-check-in.md",
)
LOCAL_LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")


def verify_skill():
    source = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    opening, frontmatter, body = source.split("---\n", 2)
    assert opening == ""
    name = re.search(r"^name: ([a-z0-9-]+)$", frontmatter, re.M).group(1)
    assert name == SKILL_NAME and len(name) <= 64
    description = re.search(r"^description: (.+)$", frontmatter, re.M).group(1)
    assert 1 <= len(description) <= 1024
    assert "license: MIT" in frontmatter
    assert len(body.splitlines()) < 100, "Keep the core instructions short."
    for filename in SKILL_FILES:
        path = ROOT / filename
        assert path.is_file() and not path.is_symlink(), filename

    def check_links(filename, allowed=None):
        path = ROOT / filename
        for raw_target in LOCAL_LINK.findall(path.read_text(encoding="utf-8")):
            target = raw_target.split("#", maxsplit=1)[0]
            if not target or ":" in target:
                continue
            link = (path.parent / target).resolve().relative_to(ROOT).as_posix()
            assert (ROOT / link).is_file(), f"Broken link in {filename}: {link}"
            if allowed is not None:
                assert link in allowed, f"Missing from archive: {link}"

    for filename in ("SKILL.md", *[f for f in SKILL_FILES if f.startswith("references/")]):
        check_links(filename, SKILL_FILES)
    for filename in ("README.md", "NOTICE.md", *[str(f.relative_to(ROOT)) for f in (ROOT / "docs").glob("*.md")]):
        check_links(filename)
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "Copyright (c) 2026 Yuchen Zhang" in notice
    assert "The above copyright notice and this permission notice" in notice


def build_archive(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w", compression=ZIP_DEFLATED) as archive:
        for filename in SKILL_FILES:
            archive.write(ROOT / filename, f"{SKILL_NAME}/{filename}")
    with ZipFile(destination) as archive:
        assert archive.testzip() is None
        assert archive.namelist() == [f"{SKILL_NAME}/{name}" for name in SKILL_FILES]
        for filename in SKILL_FILES:
            assert archive.read(f"{SKILL_NAME}/{filename}") == (ROOT / filename).read_bytes()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", type=Path, help="Write a checked skill ZIP to this location.")
    options = parser.parse_args()
    verify_skill()
    print("Skill layout, local links, and license checks passed.")
    if options.zip:
        build_archive(options.zip)
        print(f"Verified archive: {options.zip}")
