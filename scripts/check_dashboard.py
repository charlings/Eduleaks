"""Static checks for dashboard/index.html, run in CI.

- every <script> block parses (node --check)
- the page keeps its one-writer header and the data ids it reads
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

page = Path(sys.argv[1] if len(sys.argv) > 1 else "dashboard/index.html").read_text()
errors = []

if not page.startswith('<meta name="dash-one-writer">'):
    errors.append("page must start with the dash-one-writer meta line")

scripts = re.findall(r"<script>(.*?)</script>", page, re.S)
if not scripts:
    errors.append("no <script> blocks found")
for i, js in enumerate(scripts):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
    if r.returncode:
        errors.append(f"script {i} does not parse:\n{r.stderr}")

for ds in ["countries", "oos", "history", "lays_income", "gender_regions", "map", "spotlight"]:
    if f"'{ds}'" not in page and f'"{ds}"' not in page:
        errors.append(f"dataset id '{ds}' is no longer referenced")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"dashboard OK: {len(scripts)} scripts parsed")
