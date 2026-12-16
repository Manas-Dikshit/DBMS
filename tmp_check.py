import pathlib

p = pathlib.Path(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md")
s = p.read_text(encoding="utf-8", errors="replace")

# Replace Q2(a) block
old_a = """### Q2(a) — 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Introduction:** In database systems, raw facts become useful only when organized and interpreted. Understanding data-related problems in traditional file processing helps explain why DBMS is preferred.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, or codes (e.g., `RollNo=101`, `Name=Riya`). **Information** is data that has been processed, organized, or placed in context so that it becomes meaningful for decision-making (e.g., “Riya (RollNo 101) scored 78 marks in DBMS”). Thus, information adds meaning and relevance to data.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer’s address may be stored in sales files, billing files, and delivery files. This wastes storage, increases maintenance effort, and raises the chance of errors during updates.
2. **Data Inconsistency:** Data inconsistency occurs when multiple copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Redundancy often leads to inconsistency when updates are not synchronized.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined rules. Examples include **entity integrity** (primary key cannot be null and must be unique), **referential integrity** (foreign key must refer to a valid primary key or be null if allowed), **domain integrity** (values must belong to valid domains/types), and **user-defined constraints** (for example, age must be greater than or equal to zero).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no change to application programs.
   - **Physical data independence:** changes in physical storage or indexing do not require changes to conceptual or external schemas.
   - **Logical data independence:** changes in the conceptual schema have minimal impact on external schemas and applications, although this is harder to achieve. The three-schema architecture supports this idea.

**Conclusion:** Information is processed data that supports decisions. Redundancy and inconsistency reduce reliability, integrity rules protect correctness, and program–data independence reduces maintenance effort when data organization evolves."""

# try a looser match by key parts
if "Data Redundancy:" in s and "### Q2(a)" in s:
    pass
