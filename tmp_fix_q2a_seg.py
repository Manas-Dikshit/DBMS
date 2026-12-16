import pathlib

p = pathlib.Path(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md")
s = p.read_text(encoding="utf-8", errors="replace")
# Find by unique phrase within Q2(a)
i = s.find("**Answer:**", s.find("### Q2(a)"))
j = s.find("### Q2(b)", i)
seg = s[i:j]
new_seg = """**Answer:**

**Introduction:** In database systems, raw facts are useful only after they are organized, related, and interpreted in a proper context. Many weaknesses of traditional file processing come from poor control over stored data, so understanding these terms is essential before studying DBMS design and administration.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, codes, or symbols (for example, `RollNo = 101`, `Name = Riya`, `Marks = 78`). **Information** is data that has been processed, organized, summarized, or placed in context so that it becomes meaningful and useful for decision-making (for example: a student's marks converted into a result or grade). Thus, information adds meaning, relevance, and purpose to raw data.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer’s address may appear in sales files, billing files, and delivery files. This wastes storage space, increases maintenance effort, and creates a higher chance of mistakes during updates. Redundant copies also make it harder to maintain a single reliable version of the truth.
2. **Data Inconsistency:** Data inconsistency occurs when different copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Inconsistency often appears as a direct result of redundancy combined with uncontrolled updates, and it reduces trust in the database.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined business rules and constraints. Common forms include **entity integrity** (a primary key cannot be null and must uniquely identify a record), **referential integrity** (a foreign key must refer to a valid primary key or be null only when permitted), **domain integrity** (values must belong to valid data types and allowed ranges), and **user-defined constraints** (for example, salary must be greater than or equal to zero or age must be within a valid range).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no effect on application programs. **Physical data independence** means changes in physical storage, indexing methods, file organization, or access paths do not require changes to conceptual or external schemas. **Logical data independence** means changes in the conceptual schema, such as adding a new attribute or modifying relationships, have minimal impact on external schemas and applications, although this is generally harder to achieve. The three-schema architecture is designed to support this separation.

**Conclusion:** Information is processed data that supports decisions, while poor data control leads to redundancy and inconsistency. Integrity constraints protect correctness, and program–data independence reduces maintenance effort when the database evolves. Together, these concepts explain why a DBMS is more reliable than traditional file-based data management.

---

"""
if i == -1 or j == -1:
    print("NOT FOUND")
else:
    s2 = s[:i] + new_seg + s[j+len("### Q2(b) - 5 Marks\n"):]
    # simpler: keep heading
    s2 = s[:i] + new_seg + s[j:]
    p.write_text(s2, encoding="utf-8")
    print("REPLACED SEG")
