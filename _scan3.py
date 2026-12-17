from pathlib import Path
files = [
 "UNIT-WISE-STUDY-MATERIAL/UNIT-2-Relational-Algebra-Normalization/Long-Questions/Priority-1.md",
 "PREVIOUS-YEAR-QUESTIONS/2025/Long-Questions.md",
 "PREVIOUS-YEAR-QUESTIONS/2025/Short-Questions.md",
]
for f in files:
    p = Path(f)
    s = p.read_text(encoding="utf-8")
    print("===", f)
    for i,l in enumerate(s.splitlines(),1):
        if "\\" in l:
            print(i, l.encode("unicode_escape").decode("ascii")[:300])
