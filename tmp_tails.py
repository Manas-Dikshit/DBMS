import pathlib
base = pathlib.Path(r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL")
for u in ["UNIT-2-Relational-Algebra-Normalization","UNIT-3-Transaction-Management","UNIT-4-Query-Processing-Advanced-Databases"]:
    p = base/u/"Long-Questions"/"Priority-1.md"
    print(u, p.read_text(encoding="utf-8", errors="replace")[-500:])
