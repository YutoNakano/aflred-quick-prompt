import json
import sys
from pathlib import Path
from datetime import datetime

if len(sys.argv) < 2:
    sys.exit(0)

text = sys.argv[1].strip()
if not text:
    sys.exit(0)

path = Path.home() / "Documents" / "code-prompts.json"

# Ensure file exists
if not path.exists():
    path.write_text("[]")

data = json.loads(path.read_text())

item = {
    "id": datetime.now().strftime("%Y%m%d%H%M%S"),
    "text": text,
    "createdAt": datetime.now().isoformat()
}

data.insert(0, item)
path.write_text(json.dumps(data, ensure_ascii=False, indent=2))
