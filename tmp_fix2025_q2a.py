import pathlib

p = pathlib.Path(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md")
s = p.read_text(encoding="utf-8", errors="replace")

# Replace Q2(a)
old = """### Q2(a) — 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Information:** **Data** are raw facts (e.g., numbers, names). **Information** is processed/organized data that is meaningful and useful for decision-making (e.g., “Student A scored 78 in DBMS”).

1. **Data Redundancy:** Storing the same data in multiple places/files. Example: a customer address saved in billing and shipping files separately. Problems: wasted space, higher update effort, risk of mismatch.
2. **Data Inconsistency:** When different copies of the same data do not agree. Example: phone number updated in one file but not in another. Often caused by redundancy and poor control.
3. **Data Integrity:** Accuracy, validity, and consistency of data according to rules (constraints). Examples: entity integrity (PK not null/unique), referential integrity (valid FKs), domain checks (age ≥ 0).
4. **Program Data Independence:** Ability to change data structures/storage with little or no change to application programs.
   - **Physical data independence:** change storage/indexing without changing conceptual schema.
   - **Logical data independence:** change conceptual schema with minimal impact on external views/applications (harder). Achieved via the three-schema architecture.

**Conclusion:** DBMS reduces redundancy/inconsistency risks, enforces integrity, and provides data independence compared to unmanaged file systems."""
new = """### Q2(a) — 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Introduction:** In database systems, raw facts are useful only after they are organized and interpreted. Many problems in traditional file processing arise from poor control of stored data, so these terms are important for understanding why DBMS is preferred.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, or codes (for example, `RollNo = 101`, `Name = Riya`). **Information** is data that has been processed, organized, or placed in context so that it becomes meaningful for decision-making (for example, “Riya (RollNo 101) scored 78 marks in DBMS”). In short, information is data with meaning and relevance.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer’s address may appear in sales files, billing files, and delivery files. This wastes storage space, increases maintenance effort, and creates a higher chance of mistakes during updates.
2. **Data Inconsistency:** Data inconsistency occurs when different copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Redundancy often leads to inconsistency when updates are not carried out everywhere.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined rules. Common forms include **entity integrity** (primary key cannot be null and must be unique), **referential integrity** (foreign key must refer to a valid primary key or be null if allowed), **domain integrity** (values must belong to valid domains or types), and **user-defined constraints** (for example, salary must be greater than or equal to zero).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no impact on application programs. **Physical data independence** means changes in physical storage, such as indexing methods or file organization, do not require changes to conceptual or external schemas. **Logical data independence** means changes in the conceptual schema, such as adding an attribute, have minimal impact on external schemas and applications, although this is generally harder to achieve. The three-schema architecture supports this idea.

**Conclusion:** Information is processed data that supports decisions. Redundancy and inconsistency reduce reliability, integrity rules protect correctness, and program–data independence reduces maintenance effort when data organization changes over time."""
if old not in s:
    print("Q2A NOT FOUND")
else:
    s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")
    print("Q2A REPLACED")
