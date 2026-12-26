import os
from pathlib import Path


entry_path = Path(__file__).resolve().parent / "entry.txt"
entry = entry_path.read_text(encoding="utf-8")
lines = entry.splitlines()
if len(lines) != 1 or not lines[0].strip():
    raise ValueError("entry.txt must contain exactly one non-empty line")

sentence = lines[0].rstrip("\r\n")
if len(sentence) > 160:
    raise ValueError("entry.txt line must be at most 160 characters")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
print(len(sentence))
