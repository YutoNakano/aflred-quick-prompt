import json

items = [
    {
        "title": "Clear all prompts",
        "subtitle": "Press Enter to delete all saved prompts",
        "arg": "clear"
    }
]

print(json.dumps({"items": items}))
