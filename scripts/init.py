#!/usr/bin/env python3
"""Generate the two-agent research workflow into a project directory.

    python3 scripts/init.py ../my-project --name MyProject --prefix mp
    python3 scripts/init.py ../existing-repo --name Foo --prefix foo --existing --git

Copies template/ to the target, renames __PREFIX__ path segments and fills
__PROJECT__, __PREFIX__, __WORK_LANG__, __OUTPUT_LANG__. Never overwrites files.
Standard library only.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

# Language defaults of this repository's template.
DEFAULT_WORK_LANG = "中文"
DEFAULT_OUTPUT_LANG = "英文"

TEMPLATE = Path(__file__).resolve().parents[1] / "template"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", type=Path, help="project directory to create or extend")
    ap.add_argument("--name", required=True, help="project name, e.g. TreeThermal")
    ap.add_argument("--prefix", help="skill prefix, e.g. tt -> /tt-start (default: lowercase name)")
    ap.add_argument("--work-lang", default=DEFAULT_WORK_LANG, help="language for collaborating with the agents")
    ap.add_argument("--output-lang", default=DEFAULT_OUTPUT_LANG, help="language for proposals, papers, advisor material")
    ap.add_argument("--existing", action="store_true", help="allow a non-empty target; existing files are kept and reported")
    ap.add_argument("--git", action="store_true", help="git init (if needed) and commit the generated files")
    args = ap.parse_args()

    prefix = args.prefix or re.sub(r"[^a-z0-9]", "", args.name.lower())
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", prefix):
        sys.exit(f"invalid prefix {prefix!r}: use lowercase letters, digits and hyphens")
    target = args.target.expanduser().resolve()
    if target.exists() and any(target.iterdir()) and not args.existing:
        sys.exit(f"{target} is not empty; pass --existing to add the workflow without overwriting files")

    values = {
        "__PROJECT__": args.name,
        "__PREFIX__": prefix,
        "__WORK_LANG__": args.work_lang,
        "__OUTPUT_LANG__": args.output_lang,
    }
    written, skipped = [], []
    for src in sorted(TEMPLATE.rglob("*")):
        if src.is_dir() or src.name == ".DS_Store":
            continue
        rel = src.relative_to(TEMPLATE).as_posix().replace("__PREFIX__", prefix)
        dest = target / rel
        if dest.exists():
            skipped.append(rel)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = src.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            shutil.copy2(src, dest)
        else:
            for token, value in values.items():
                text = text.replace(token, value)
            dest.write_text(text, encoding="utf-8")
        written.append(rel)

    print(f"Wrote {len(written)} files to {target} (skill prefix: {prefix})")
    if skipped:
        print("Kept existing files (merge by hand):")
        for rel in skipped:
            print(f"  {rel}")

    if args.git:
        if not (target / ".git").exists():
            subprocess.run(["git", "init", "-q", "-b", "main"], cwd=target, check=True)
        subprocess.run(["git", "add", "--", *written], cwd=target, check=True)
        subprocess.run(
            ["git", "commit", "-q", "-m", f"[T-000] init: add two-agent research workflow ({prefix}-*)"],
            cwd=target,
            check=True,
        )
        print("Committed generated files.")

    print(f"Next: cd {target} && python3 scripts/check_workflow.py, then fill PROJECT.md and workflow/collaboration.md")


if __name__ == "__main__":
    main()
