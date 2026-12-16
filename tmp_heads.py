import pathlib, re
base = pathlib.Path(r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL")
for u in ["UNIT-1-Database-Fundamentals-ER-Model","UNIT-2-Relational-Algebra-Normalization","UNIT-3-Transaction-Management","UNIT-4-Query-Processing-Advanced-Databases"]:
    p = base/u/"Long-Questions"/"Priority-1.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    print(u, [m.group(0) for m in re.finditer(r'^## .*', s, re.M)][:8])
