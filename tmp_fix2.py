text = open(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md", "r", encoding="utf-8", errors="replace").read()
# replace Q2(a)
a_old = """### Q2(a) � 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Introduction:** In database systems, raw facts become useful only when organized and interpreted. Understanding data-related problems in traditional file processing helps explain why DBMS is preferred.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, or codes (e.g., `RollNo=101`, `Name=Riya`). **Information** is data that has been processed, organized, or placed in context so that it becomes meaningful for decision-making (e.g., �Riya (RollNo 101) scored 78 marks in DBMS�). Thus, information adds meaning and relevance to data.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer�s address may be stored in sales files, billing files, and delivery files. This wastes storage, increases maintenance effort, and raises the chance of errors during updates.
2. **Data Inconsistency:** Data inconsistency occurs when multiple copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Redundancy often leads to inconsistency when updates are not synchronized.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined rules. Examples include **entity integrity** (primary key cannot be null and must be unique), **referential integrity** (foreign key must refer to a valid primary key or be null if allowed), **domain integrity** (values must belong to valid domains/types), and **user-defined constraints** (for example, age must be greater than or equal to zero).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no change to application programs.
   - **Physical data independence:** changes in physical storage or indexing do not require changes to conceptual or external schemas.
   - **Logical data independence:** changes in the conceptual schema have minimal impact on external schemas and applications, although this is harder to achieve. The three-schema architecture supports this idea.

**Conclusion:** Information is processed data that supports decisions. Redundancy and inconsistency reduce reliability, integrity rules protect correctness, and program�data independence reduces maintenance effort when data organization evolves."""
a_new = """### Q2(a) — 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Introduction:** In database systems, raw facts are useful only after they are organized, related, and interpreted in a proper context. Many weaknesses of traditional file processing come from poor control over stored data, so understanding these terms is essential before studying DBMS design and administration.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, codes, or symbols (for example, `RollNo = 101`, `Name = Riya`, `Marks = 78`). **Information** is data that has been processed, organized, summarized, or placed in context so that it becomes meaningful and useful for decision-making (for example, “Riya (RollNo 101) scored 78 marks in DBMS, so she has passed the internal assessment”). Thus, information adds meaning, relevance, and purpose to raw data.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer’s address may appear in sales files, billing files, and delivery files. This wastes storage space, increases maintenance effort, and creates a higher chance of mistakes during updates. Redundant copies also make it harder to maintain a single reliable version of the truth.
2. **Data Inconsistency:** Data inconsistency occurs when different copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Inconsistency often appears as a direct result of redundancy combined with uncontrolled updates, and it reduces trust in the database.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined business rules and constraints. Common forms include **entity integrity** (a primary key cannot be null and must uniquely identify a record), **referential integrity** (a foreign key must refer to a valid primary key or be null only when permitted), **domain integrity** (values must belong to valid data types and allowed ranges), and **user-defined constraints** (for example, salary must be greater than or equal to zero or age must be within a valid range).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no effect on application programs. **Physical data independence** means changes in physical storage, indexing methods, file organization, or access paths do not require changes to conceptual or external schemas. **Logical data independence** means changes in the conceptual schema, such as adding a new attribute or modifying relationships, have minimal impact on external schemas and applications, although this is generally harder to achieve. The three-schema architecture is designed to support this separation.

**Conclusion:** Information is processed data that supports decisions, while poor data control leads to redundancy and inconsistency. Integrity constraints protect correctness, and program–data independence reduces maintenance effort when the database evolves. Together, these concepts explain why a DBMS is more reliable than traditional file-based data management."""
if a_old not in text:
    print("NO")
else:
    text = text.replace(a_old, a_new, 1)
    open(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md", "w", encoding="utf-8").write(text)
    print("YES")
