from pathlib import Path

path = Path.home() / "Documents" / "code-prompts.json"
path.write_text("[]")
