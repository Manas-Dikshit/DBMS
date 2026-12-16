# December 2023 (SET 3) — Section A: Compulsory Short Questions

1. **What is Data Dependence?** (2 marks)  
   **Data dependence** means application programs depend on the structure/organization of data files. If file structure (format, storage) changes, programs may need changes. Types: **program–data dependence** (file systems) vs **data independence** in DBMS (changes hidden by schema levels).

2. **What is an ISA relationship?** (2 marks)  
   An **ISA (“is-a”) relationship** represents a specialization/generalization hierarchy in EER: a subclass is a specialized type of a superclass (e.g., `CAR ISA VEHICLE`). Subclasses inherit attributes/relationships of the superclass and follow disjoint/overlap and total/partial constraints.

3. **What are degrees and cardinality ratio of a relationship?** (2 marks)  
   - **Degree:** Number of entity types participating in a relationship (unary degree 1, binary 2, ternary 3, etc.).  
   - **Cardinality ratio:** Maximum number of relationship instances an entity can participate in (e.g., **1:1, 1:N, M:N**).

4. **What is the difference between Trivial and Non-Trivial Functional Dependencies?** (2 marks)  
   - **Trivial FD:** `X → Y` is trivial if `Y ⊆ X` (always true). Example: `{A,B} → A`.  
   - **Non-trivial FD:** `X → Y` is non-trivial if `Y ⊈ X` (gives new information). Example: `A → B`.

5. **When is a Query Language called Relationally Complete?** (2 marks)  
   A query language is **relationally complete** if it can express all queries expressible in **relational algebra** (or equivalently in safe relational calculus). SQL is considered relationally complete in this sense (with extensions aside).

6. **How is a Query Language different from a general-purpose programming language?** (2 marks)  
   A **query language** (e.g., SQL) is **declarative**: user specifies *what* data is wanted, not *how* to compute it. A **general-purpose programming language** (e.g., Java, C) is **procedural/imperative**: specifies step-by-step how to perform operations and can do arbitrary computation, I/O, control flow beyond queries.

7. **How many minimum number of tables are required for the given ER diagram in the relational model?** (2 marks)  
   *(Cannot be determined from text alone here — depends on the diagram.)* **Answer:** `[Refer to the given ER diagram in the original paper; typically count strong entities + weak entities + M:N relationships (and apply mapping rules). State the count after mapping.]`

8. **What are Growing Phase and Shrinking Phase in 2-PL protocols?** (2 marks)  
   - **Growing phase:** Transaction may **acquire** locks but **cannot release** any lock.  
   - **Shrinking phase:** Transaction may **release** locks but **cannot acquire** any new lock. Basic 2-PL uses these phases to ensure conflict serializability.

9. **Why is query optimization essential in query processing?** (2 marks)  
   Because the same query can be executed by many equivalent plans with very different costs (I/O, CPU). **Query optimization** chooses an efficient execution plan (using heuristics/statistics) to reduce response time and resource usage.

10. **What is a Column Store Database?** (2 marks)  
    A **column store (column-oriented) database** stores data **column-wise** instead of row-wise. It is efficient for analytical queries that read few columns over many rows (better compression, less I/O). Common in data warehouses/analytics.

11. **List all properties of a Data Warehouse suggested by William H. Inmon.** (part of Section A list)  
    **Subject-oriented, Integrated, Time-variant, Non-volatile.**
