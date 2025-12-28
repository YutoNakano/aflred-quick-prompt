import json
import sys
from pathlib import Path

path = Path.home() / "Documents" / "code-prompts.json"
query = (sys.argv[1].strip().lower() if len(sys.argv) > 1 else "")

# Load data safely
data = []
if path.exists():
    try:
        data = json.loads(path.read_text())
        if not isinstance(data, list):
            data = []
    except Exception:
        data = []

items = []

# Filter: if query is empty -> show all, else search
for i, d in enumerate(data):
    text = str(d.get("text", "")).strip()
    if not text:
        continue
    if query and query not in text.lower():
        continue

    uid = str(d.get("id") or i)
    created = str(d.get("createdAt", "")).strip()

    items.append({
        "uid": uid,
        "title": text,
        "subtitle": created if created else "Saved memo",
        "arg": text,
        "text": {
            "copy": text,
            "largetype": text
        }
    })

if not items:
    items.append({
        "title": "No memos found" if query else "No memos yet",
        "subtitle": "Use `m <text>` to save one",
        "valid": False
    })

print(json.dumps({"items": items}, ensure_ascii=False))
