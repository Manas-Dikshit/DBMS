# December 2024 (SET 2) — Section A: Compulsory Short Questions (10 × 2)

## Q1. Draw the ER-diagram notations used to represent: Identifying Relationship, Derived Attributes, Composite Attributes, Relationship. (2 marks)
**Text/ASCII descriptions (exam drawing guide):**
- **Identifying Relationship:** Diamond drawn with **double lines** (or labeled identifying) connecting weak entity to owner; weak entity in **double rectangle**.  
- **Derived Attribute:** Ellipse drawn with a **dashed outline** (e.g., `Age` derived from `DOB`).  
- **Composite Attribute:** Ellipse connected to sub-attributes by lines (e.g., `Name` connected to `FirstName, LastName`).  
- **Relationship:** **Diamond** connecting entity rectangles (single line unless total participation shown by double line in some texts; standard: diamond = relationship).

*(If drawing by hand, use standard Chen/EER notation as taught.)*

---

## Q2. What is the difference between External and Logical Schemas of a Database? (2 marks)
| External Schema | Logical (Conceptual) Schema |
|---|---|
| User/application **views** of the database (subsets, derived data). | **Overall logical structure** of the whole database (entities, relations, constraints). |
| Multiple external schemas possible. | One conceptual schema (typically). |
| Hides complexity and shows only relevant data to users. | Independent of storage; describes what data is stored logically. |

---

## Q3. Convert the following Relational Algebra statement to SQL statements: (2 marks)
\( Result \leftarrow \pi_{eno,dno,ename,dname,age}(Employee \bowtie_{eno=dno} Department) \)

**SQL:**
```sql
SELECT eno, dno, ename, dname, age
FROM Employee
JOIN Department ON Employee.eno = Department.dno;
-- Or use NATURAL JOIN only if attribute names match exactly in both tables (here eno vs dno differ), so use ON.
```
(If the join was intended on a same-named key, adjust; as written: condition `eno = dno`.)

---

## Q4. What is cardinality and degree of a relationship? (2 marks)
- **Cardinality (of relationship/participation context in some texts):** Often means **cardinality ratio** — maximum number of relationship instances an entity can participate in (**1:1, 1:N, M:N**). (Exam answer expects this meaning unless stated otherwise.)
- **Degree of a relationship:** Number of **entity types** participating in the relationship. Examples: unary (degree 1), binary (degree 2), ternary (degree 3).

---

## Q5. What is Index Sequential Access Method (ISAM)? (2 marks)
**ISAM** is a file organization/indexing method where records are stored in **key sequence** and accessed using a **static hierarchical index** (cylinder/track or multi-level index) plus an overflow area for insertions. It supports both **sequential** and **indexed (direct)** access by key, but overflows can degrade performance if many inserts occur.

---

## Q6. What is 2-Phase Locking Protocol (2-PL)? (2 marks)
**2-PL** requires each transaction to follow two phases: **Growing phase** (may acquire locks, cannot release any) and **Shrinking phase** (may release locks, cannot acquire new ones). Basic 2-PL guarantees **conflict serializability** (but not deadlock-free by itself).

---

## Q7. What is a conflict serializable schedule? (2 marks)
A schedule is **conflict serializable** if it can be transformed into some **serial schedule** by swapping **non-conflicting** operations. (Non-conflicting = different transactions on same item with no write-write/read-write conflict in that order context? Or more carefully: operations conflict if same item, different Tx, at least one write; swapping non-conflicting operations yields equivalent schedule.) A standard test: **precedence graph is acyclic**.

---

## Q8. Draw the Query Tree of the following Relational Algebra statement: (2 marks)
\( \sigma_{\text{project.start\_date}>'11-09-2010'}\left(\pi_{\text{dname,pdno,allocation,pname}}(Department \bowtie_{\text{dno=pdno}} Project)\right) \)

**Query tree (ASCII):**
```
        π (dname, pdno, allocation, pname)
                        \
            σ (project.start_date > '11-09-2010')
                            \
                ⋈ (dno = pdno)
                /              \
        Department              Project
```

---

## Q9. What are the properties of a Data Warehouse according to William H. Inmon? (2 marks)
According to **William H. Inmon**, a data warehouse is:
- **Subject-oriented** (organized by subjects like sales, customers)
- **Integrated** (consistent data from multiple sources)
- **Time-variant** (stores historical data over time)
- **Non-volatile** (data is stable; loaded and accessed, not frequently updated in place like OLTP)

---

## Q10. What is a key-value store database? (2 marks)
A **key-value store** is a NoSQL database that stores data as a collection of **key–value pairs**, where each key is unique and used to retrieve its associated value. It is simple, highly scalable, and fast for lookups by key (e.g., Redis, DynamoDB in key-value mode). Values may be opaque or structured depending on the system.
