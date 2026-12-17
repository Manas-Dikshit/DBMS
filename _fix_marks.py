from pathlib import Path
import re

for p in Path(".").rglob("*.md"):
    try:
        s = p.read_text(encoding="utf-8")
    except Exception:
        continue
    orig = s
    # Replace replacement chars and broken patterns
    s = s.replace("\ufffd", "—")
    s = s.replace("�?", "—")
    s = s.replace("�?", "–")
    # Fix the long-dash mess in marks
    s = re.sub(r"\(5\s*�?\s*8 marks\)", "(5–8 marks)", s)
    s = re.sub(r"\(5\s*�?\s*6 marks\)", "(5–6 marks)", s)
    # If still broken, be explicit
    s = s.replace("(5�8 marks)", "(5–8 marks)")
    s = s.replace("(5�6 marks)", "(5–6 marks)")
    s = s.replace("�8 marks", "–8 marks")
    s = s.replace("�6 marks", "–6 marks")
    if s != orig:
        p.write_text(s, encoding="utf-8", newline="\n")
        print("fixed:", p.relative_to(Path(".")))
