import pathlib
for p in sorted(pathlib.Path(r"DBMS-Complete-Question-Bank").rglob("*.md")):
    s = p.read_text(encoding="utf-8", errors="replace")
    if "Extra explanation" in s:
        print(s.count("Extra explanation"), p)
