"""Check relative Markdown links and anchors in README, guide/ and examples/ of this repo."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


errors = []
files = [root / "README.md", *(root / "guide").rglob("*.md"), *(root / "examples").rglob("*.md")]
for path in files:
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" in link or link.startswith(("#", "mailto:")):
            continue
        target, _, anchor = link.partition("#")
        dest = (path.parent / target).resolve()
        rel = path.relative_to(root)
        if not dest.exists():
            errors.append(f"{rel}: broken link {link}")
        elif anchor and dest.suffix == ".md":
            heads = {slug(h) for h in re.findall(r"^#+ (.+)$", dest.read_text(encoding="utf-8"), re.M)}
            if anchor not in heads:
                errors.append(f"{rel}: missing anchor {link}")
if errors:
    sys.exit("\n".join(errors))
print(f"OK: links in {len(files)} files")
