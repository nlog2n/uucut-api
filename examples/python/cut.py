"""Usage: UUCUT_KEY=sk_... python cut.py [request.json]  (needs: pip install httpx)"""
import json
import os
import sys
from pathlib import Path

import httpx

path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent / "requests" / "simple.json"
task = json.loads(Path(path).read_text())
headers = {"Authorization": f"Bearer {os.environ['UUCUT_KEY']}"}

# Free check first: errors here mean some parts cannot be cut as given
check = httpx.post("https://uucut.cc/api/v1/validate", json=task, headers=headers, timeout=30).json()
for issue in check["issues"]:
    print(f"{issue['severity']}: {issue['message']} ({issue['hint']})")

r = httpx.post("https://uucut.cc/api/v1/cut", params={"share": "true"}, json=task, headers=headers, timeout=60)
if r.status_code != 200:
    err = r.json().get("error", {})
    sys.exit(f"{r.status_code} {err.get('code')}: {err.get('message')} {err.get('hint', '')}")
result = r.json()
print(result["summary"])
print("Layouts:", result["share_url"])
for d in result["distributions"]:
    print(f"  {d['occurance']} x sheet {d['sheet_id']} ({d['width']} x {d['height']}): "
          f"{len(d['layout'])} parts, utilization {d['utility']:.1%}")
