"""Check routing and relative references of the two whale guides offline."""

import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills = root / ".agents" / "skills"
entry = (skills / "autoresearch" / "SKILL.md").read_text()
for name in ("whale-data-audit", "whale-acoustic-validation"):
    path = skills / name / "SKILL.md"
    text = path.read_text()
    if (
        not text.startswith(f"---\nname: {name}\ndescription: ")
        or f"../{name}/SKILL.md" not in entry
    ):
        raise ValueError(f"Check discovery for {name}")
    for link in re.findall(r"\]\(([^)#]+)", text):
        target = (path.parent / link).resolve()
        if not target.is_relative_to(root) or not target.exists():
            raise ValueError(f"Check {name} link {link}")
    print(name, "OK")
