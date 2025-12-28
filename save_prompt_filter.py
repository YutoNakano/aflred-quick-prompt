import json
import sys

# Get input text
if len(sys.argv) < 2:
    sys.exit(0)

text = sys.argv[1].strip()
if not text:
    sys.exit(0)

items = [{
    "title": f'Save memo: "{text}"',
    "subtitle": "Press Enter to save",
    "arg": text
}]

print(json.dumps({"items": items}, ensure_ascii=False))
