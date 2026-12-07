"""Workflow consistency check. Run with `python3 scripts/check_workflow.py` from any checkout.

Checks (stdlib only):
  1. Relative Markdown links and #anchors resolve (raw emails/meetings are skipped).
  2. tasks/INDEX.md has unique task IDs, every task folder is indexed once,
     and every non-Backlog task has a folder.
  3. Every shared skill in workflow/skills/ has a Claude Code entry (.claude/skills)
     and a Codex entry (.agents/skills) that point back to it, and only the
     *-handoff / *-experiment skills are explicit-only on both clients.
  4. No unfilled init placeholders remain (tokens of the form __NAME__ from init.py).
"""
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
SKIP_LINKS = ("docs/meetings/", "docs/emails/")
MANUAL_SUFFIXES = ("-handoff", "-experiment")
# Built from parts so that init.py does not fill them in here.
PLACEHOLDERS = tuple(f"__{t}__" for t in ("PROJECT", "PREFIX", "WORK_LANG", "OUTPUT_LANG"))


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def tracked(pattern):
    try:
        out = subprocess.check_output(
            ["git", "ls-files", pattern], cwd=root, text=True, stderr=subprocess.DEVNULL
        )
        return [root / n for n in out.splitlines()]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [p for p in root.rglob(pattern) if ".git" not in p.parts]


def slug(heading):
    """Approximate GitHub heading anchors."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


# 1. Links
for path in tracked("*.md"):
    rel = path.relative_to(root).as_posix()
    if rel.startswith(SKIP_LINKS) or not path.exists():
        continue
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if "://" in link or link.startswith(("#", "mailto:")):
            continue
        target, _, anchor = link.partition("#")
        check(not target.startswith(("/", "~")), f"{rel}: absolute link {link}")
        dest = (path.parent / target).resolve()
        check(dest.exists(), f"{rel}: broken link {link}")
        if anchor and dest.is_file() and dest.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", dest.read_text(encoding="utf-8"), re.M)
            check(anchor in {slug(h) for h in headings}, f"{rel}: missing anchor {link}")

# 2. Task index
tasks = root / "tasks"
rows = re.findall(
    r"^\| \[?(T-\d+)[^|]*\|[^|]*\|[^|]*\| ([A-Za-z ]+?) \|",
    (tasks / "INDEX.md").read_text(encoding="utf-8"),
    re.M,
)
states = dict(rows)
check(rows and len(rows) == len(states), "duplicate or missing task IDs in tasks/INDEX.md")
folders = [p.name.split("-")[1] for p in tasks.glob("T-*-*") if p.is_dir()]
for number in folders:
    check("T-" + number in states, f"task folder T-{number} not in index")
    check(folders.count(number) == 1, f"task number T-{number} used by several folders")
for task, state in rows:
    if state not in ("Backlog", "Cancelled"):
        check(task[2:] in folders, f"{task} is {state} but has no folder")

# 3. Skills
names = {p.stem for p in (root / "workflow/skills").glob("*.md")}
check(names, "no shared skills in workflow/skills/")
prefixes = {n.rsplit("-", 1)[0] for n in names}
check(len(prefixes) == 1, f"skills use more than one prefix: {sorted(prefixes)}")
for client in (".claude", ".agents"):
    base = root / client / "skills"
    found = {p.name for p in base.glob(f"{next(iter(prefixes))}-*") if p.is_dir()}
    check(found == names, f"{client}/skills differs from workflow/skills: {sorted(found ^ names)}")
    for name in names:
        entry = base / name
        body = (entry / "SKILL.md").read_text(encoding="utf-8")
        check(f"name: {name}\n" in body, f"{client}/{name}: wrong name")
        check(f"workflow/skills/{name}.md" in body, f"{client}/{name}: does not point to shared body")
        manual = name.endswith(MANUAL_SUFFIXES)
        if client == ".claude":
            disabled = "disable-model-invocation: true" in body
        else:
            policy = entry / "agents/openai.yaml"
            disabled = policy.exists() and "allow_implicit_invocation: false" in policy.read_text(encoding="utf-8")
        check(disabled == manual, f"{client}/{name}: explicit-only policy should be {manual}")

# 4. Placeholders
for path in tracked("*"):
    if path.is_file():
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for token in PLACEHOLDERS:
            check(token not in text, f"{path.relative_to(root)}: unfilled {token}")

print(f"OK: links, {len(states)} tasks, {len(names)} skills per client")
