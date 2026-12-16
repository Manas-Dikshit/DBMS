import pathlib

files = [
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2022\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2023\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2024\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-1-Database-Fundamentals-ER-Model\Long-Questions\Priority-1.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-1-Database-Fundamentals-ER-Model\Long-Questions\Priority-2.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-2-Relational-Algebra-Normalization\Long-Questions\Priority-1.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-2-Relational-Algebra-Normalization\Long-Questions\Priority-2.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-3-Transaction-Management\Long-Questions\Priority-1.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-3-Transaction-Management\Long-Questions\Priority-2.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-4-Query-Processing-Advanced-Databases\Long-Questions\Priority-1.md",
    r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL\UNIT-4-Query-Processing-Advanced-Databases\Long-Questions\Priority-2.md",
]
for f in files:
    p = pathlib.Path(f)
    s = p.read_text(encoding="utf-8", errors="replace")
    c = s.count("**Answer:**")
    print(c, f)
