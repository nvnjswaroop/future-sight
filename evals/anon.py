#!/usr/bin/env python3
"""Anonymize run outputs: config names become letters, key kept outside blind/."""
import json
import pathlib
import re

root = pathlib.Path(__file__).parent
runs = root / "runs"
blind = root / "blind"
blind.mkdir(exist_ok=True)

key = {}
for prompt_dir in sorted(p for p in runs.iterdir() if p.is_dir()):
    for config_dir in sorted(p for p in prompt_dir.iterdir() if p.is_dir()):
        out = config_dir / "output.md"
        if not out.exists():
            continue
        letter = chr(65 + len(key) % 26)
        key[f"{prompt_dir.name}-{config_dir.name}"] = letter
        text = out.read_text(errors="replace")
        text = re.sub(r"(v0\.2\.?0?|v0\.1|baseline|no skill)", "CONFIG", text, flags=re.I)
        (blind / f"eval-{prompt_dir.name}-{letter}.md").write_text(text)

(root / "blind-key.json").write_text(json.dumps(key, indent=2))
print(json.dumps(key, indent=2))