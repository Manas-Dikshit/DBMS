# December 2022 (SET 4) — Section A: Compulsory Short Questions (10 × 2)

1. **What is the difference between Multivalued Attributes and Composite Attributes?** (2 marks)  
   - **Composite attribute:** Can be divided into smaller subparts with meanings (e.g., `Name` → `FirstName, LastName`, `Address` → Street/City/PIN).  
   - **Multivalued attribute:** Can have **multiple values** for the same entity (e.g., multiple `PhoneNumbers`, multiple `Skills`). Stored as separate table in relational mapping usually.

2. **What is the difference between a Schema and an Entity?** (2 marks)  
   - **Schema:** The **logical description/structure** of the database (or a part) — defines tables, attributes, types, constraints (e.g., relation schema `Student(RollNo,Name,Dept)`).  
   - **Entity:** A **real-world object/instance concept** represented in ER model (e.g., a particular student). Entity set is a collection; schema is the design/definition.

3. **What are Degrees of a Relationship and Cardinality Ratio of a Relationship in an ER Model?** (2 marks)  
   - **Degree:** Number of entity types involved in the relationship (binary=2, ternary=3, unary=1).  
   - **Cardinality ratio:** Maximum number of relationship instances an entity can participate in (**1:1, 1:N, M:N**).

4. **What is the difference between Trivial and Non-Trivial Functional Dependencies?** (2 marks)  
   - **Trivial:** `X → Y` and `Y ⊆ X` (always true). Example: AB→A.  
   - **Non-trivial:** `Y ⊈ X` (provides real constraint). Example: A→B.

5. **When is a Query Language called Relationally Complete?** (2 marks)  
   When it can express every query that can be expressed in **relational algebra** (equivalently, safe relational calculus). SQL (core) is relationally complete.

6. **What are the semantics of attributes in a relation?** (2 marks)  
   Each attribute has a **name** and is defined over a **domain** (set of allowed atomic values). The attribute represents a property of the entity/relationship modeled by the relation; tuple values for that attribute must come from its domain (domain constraint).

7. **Calculate the number of disk blocks required to accommodate a database file if the number of records in the file is 10,000, each of size 50 bytes (assume fixed-size records). Given the size of each disk block is 512 bytes.** (2 marks)  
   Records per block = floor(512 / 50) = floor(10.24) = 10.  
   Blocks needed = ceil(10000 / 10) = **1000 blocks**.

8. **Why is Query Optimization essential in Query Processing?** (2 marks)  
   Many equivalent query plans exist with different costs. Optimization selects a plan with lower estimated I/O/CPU time (using heuristics/statistics) to improve performance and reduce resource usage.

9. **What is a Mobile Database?** (2 marks)  
   A **mobile database** is a database that supports mobile computing: data can be stored/accessed on mobile devices or synchronized with central servers, often handling disconnections, limited bandwidth, and location-dependent data.

10. **What is a Data Warehouse?** (2 marks)  
    A **data warehouse** is a subject-oriented, integrated, time-variant, non-volatile repository of data used for analysis and decision support (OLAP), typically populated from operational databases via ETL.
