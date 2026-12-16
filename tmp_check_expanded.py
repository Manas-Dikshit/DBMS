import pathlib
files = list(pathlib.Path(r"DBMS-Complete-Question-Bank").rglob("*.md"))
for p in files:
    s = p.read_text(encoding="utf-8", errors="replace")
    if "Extra explanation" in s or "Extra Explanation" in s:
        print(s.count("Extra explanation") + s.count("Extra Explanation"), p)
