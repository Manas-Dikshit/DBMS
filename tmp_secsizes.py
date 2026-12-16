import pathlib, re

files = [
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2022\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2023\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2024\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md",
]
for f in files:
    s = pathlib.Path(f).read_text(encoding="utf-8", errors="replace")
    heads = list(re.finditer(r'^### (Q\d+\([ab]\)|Q\d+)[^\n]*', s, re.M))
    print("\n", f)
    for i, m in enumerate(heads):
        st = m.start()
        en = heads[i+1].start() if i+1 < len(heads) else len(s)
        print(m.group(0)[:65], en-st)
