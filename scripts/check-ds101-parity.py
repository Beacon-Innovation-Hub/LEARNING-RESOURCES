"""Compare public DS101 Markdown exports, including the release candidate."""
import os
import re
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import quote

ref=os.environ.get("DS101_TRACKER_REF","main")
if not re.fullmatch(r"main|[0-9a-f]{40}",ref):
    raise SystemExit("Use main or an exact tracker commit SHA")
root=Path(__file__).resolve().parents[1]/"DATA SCIENCE"/"Data Scientist"
names=[f"DS101_V1.{i}_Module_{i:02}.md" for i in range(1,7)]+["DS101_V1.9_RELEASE_CANDIDATE.md"]
for name in names:
    url=f"https://raw.githubusercontent.com/learnxul-lang/BIH-competence-tracker/{ref}/docs/ds101/{quote(name)}"
    with urlopen(url,timeout=30) as response:
        upstream=response.read()
    if upstream!=(root/name).read_bytes():
        raise SystemExit(f"DS101 curriculum mismatch: {name}")
    print(f"Exact parity: {name}")
