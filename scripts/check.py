# SPDX-License-Identifier: Apache-2.0
"""Offline structural checks for the curated directory; Python 3 standard library only."""
from pathlib import Path
import re
import json
import subprocess

root = Path(__file__).resolve().parents[1]
text = (root / "README.md").read_text()
assert not re.search(r"^(<<<<<<<|=======|>>>>>>>)", text, re.M), "Unresolved merge conflict"
rows = [line for line in text.splitlines() if line.startswith("| [")]
expected = int(re.search(r"\*\*(\d+) curated projects and resources\.\*\*", text)[1])
assert len(rows) == expected, f"Update the project count: {len(rows)} entries, header says {expected}"
names, sources = [], []
for row in rows:
    cells = row.split("|")[1:-1]
    assert len(cells) == 3 and all(cell.strip() for cell in cells), f"Expected three nonempty columns: {row}"
    match = re.fullmatch(r" \[([^]]+)\]\((https://[^ )]+)\) ", cells[0])
    assert match, f"Use an HTTPS official project link: {cells[0]}"
    names.append(match[1].casefold())
    sources.append(match[2].rstrip("/").casefold())
    assert "https://" in cells[2], f"Link artifact/license evidence: {match[1]}"
assert len(names) == len(set(names)), "Duplicate project names"
assert len(sources) == len(set(sources)), "Duplicate primary project links"
assert "CONTRIBUTING.md" in text, "Link the contribution guide"
for match in re.finditer(r"\]\((?!https?://|#)([^ )]+)\)", text):
    assert (root / match[1].split("#")[0]).exists(), f"Missing local link: {match[1]}"
for file in ["LICENSE", "LICENSE-APACHE", "LICENSING.md", "CONTRIBUTING.md", ".github/pull_request_template.md", ".github/ISSUE_TEMPLATE/suggest-resource.yml", ".github/ISSUE_TEMPLATE/correction.yml"]:
    assert (root / file).is_file(), f"Missing community file: {file}"
assert not (root / ".github/workflows").exists(), "Use local validation; no GitHub Actions workflows"
subprocess.run(["git", "diff", "--check"], cwd=root, check=True)
print(f"Verified {len(rows)} unique entries, table columns, local links and contribution files.")

review = json.loads((root / "reviews/sources.json").read_text())
assert review["schemaVersion"] == 1
seen = set()
for project in review["projects"]:
    assert project["project"] not in seen, "Duplicate reviewed project"
    seen.add(project["project"])
    assert re.fullmatch(r"[a-f0-9]{40}", project["sourceRevision"]), project["project"]
    assert project["files"], project["project"]
    for source in project["files"]:
        assert re.fullmatch(r"[a-f0-9]{64}", source["sha256"]), source["path"]
        assert project["sourceRevision"] in source["url"], source["path"]
    if "modelCard" in project:
        card = project["modelCard"]
        assert re.fullmatch(r"[a-f0-9]{40}", card["commit"]), card["model"]
        assert re.fullmatch(r"[a-f0-9]{64}", card["sha256"]), card["model"]
print(f"Verified {len(seen)} historical review records and pinned source identities.")
