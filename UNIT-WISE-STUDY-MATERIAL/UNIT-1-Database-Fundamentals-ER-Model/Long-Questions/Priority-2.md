# Unit 1 — Long Questions (Priority 2)

## Q1) What is Information? Explain data redundancy, data inconsistency, data integrity and program-data independence. (5–6 marks)

### Introduction
Data and information are central to database systems. Poor data management leads to redundancy, inconsistency, and integrity problems. DBMS aims to provide correct, consistent, and independent data access.

### Definition of Information
**Data** are raw facts (e.g., `101`, `Riya`, `85`). **Information** is processed/organized data that is meaningful and useful for decision-making (e.g., “Student Riya (Roll 101) scored 85 marks in DBMS”). In short, information = data + context/processing.

### Data Redundancy
**Data redundancy** means the same data is stored in multiple places/files.
- **Example:** A student’s address stored in admission records, library records, and hostel records.
- **Problems:** Wasted storage, higher update cost, risk of inconsistency.

### Data Inconsistency
**Data inconsistency** occurs when different copies of the same data do not match.
- **Example:** Updated phone number in one file but old number remains in another file.
- **Cause:** Often due to redundancy and poor control over updates.

### Data Integrity
**Data integrity** means data is accurate, valid, and consistent according to rules/constraints.
- Types (common): **entity integrity** (primary key not null/unique), **referential integrity** (foreign keys valid), **domain integrity** (valid values/types), **user-defined constraints** (e.g., salary ≥ 0).
- **Example:** `RollNo` must be unique; `DeptID` in `Student` must exist in `Department`.

### Program–Data Independence
**Program–data independence** means application programs do not depend on the physical storage structure or certain logical changes of data.
- **Physical data independence:** Change storage (indexing, file organization) without changing conceptual/logical schema and applications.
- **Logical data independence:** Change conceptual schema (e.g., add an attribute) with minimal impact on external views/applications (harder to achieve fully).
- DBMS provides this through the **three-schema architecture** (external, conceptual, internal levels).

### Conclusion
Information gives meaning to data. Redundancy and inconsistency harm reliability; integrity rules protect correctness; program–data independence reduces maintenance effort when data structures evolve.

---


**Extra explanation:** Information becomes useful only after data is given context and processed. In an exam answer, connect the four database problems explicitly: redundancy creates duplicate copies, inconsistency makes copies disagree, integrity rules keep values valid, and program–data independence protects programs from storage and schema changes.

## Q2) Explain different types of attributes in ER diagrams with examples. (5–6 marks)

### Introduction
Attributes describe properties of entities or relationships in an ER model. Correct classification helps in accurate schema design and mapping.

### Types of attributes (with examples)
1. **Simple (Atomic) attribute:** Cannot be divided further.
   - Example: `Age`, `RollNo`, `Salary`.

2. **Composite attribute:** Can be divided into smaller subparts (meaningful components).
   - Example: `Name` → `FirstName`, `MiddleName`, `LastName`.
   - Example: `Address` → `Street`, `City`, `PIN`.

3. **Single-valued attribute:** Has a single value for an entity.
   - Example: `DateOfBirth`, `EmpID`.

4. **Multi-valued attribute:** Can have multiple values for the same entity.
   - Example: `PhoneNumbers` for a person, `Skills` for an employee.
   - In relational mapping, usually converted to a separate table.

5. **Derived attribute:** Value can be computed from other attributes/stored data.
   - Example: `Age` derived from `DateOfBirth`; `TotalMarks` derived from subject marks.
   - Often not stored physically (shown by dashed oval in ER notation).

6. **Key attribute:** Uniquely identifies an entity instance.
   - Example: `EmpID` for `EMPLOYEE`, `RollNo` for `STUDENT`.
   - An entity may have a **composite key** (multiple attributes together).

### Example (textual ER note)
`STUDENT(RollNo [key], Name [composite], DOB, Age [derived], Phone [multi-valued])`.

### Conclusion
ER attributes are classified as simple/composite, single/multi-valued, derived, and key attributes. This classification guides constraints and relational mapping (especially multi-valued and composite handling).

---


**Extra explanation:** Attribute classification helps mapping. Composite attributes become multiple columns, multi-valued attributes usually become a separate relation, derived attributes may be computed instead of stored, and key attributes identify entity instances. Always give one example for each type.

## Q3) What is an Entity-Relationship model? Explain its components. (5–6 marks)

### Introduction
The Entity-Relationship (ER) model is a high-level conceptual data model used to design databases. It describes the data requirements of an application in terms of entities, relationships, and attributes.

### Definition
An **Entity-Relationship model** represents real-world objects (entities) and their associations (relationships) along with their properties (attributes), independent of any specific DBMS implementation.

### Main components
1. **Entity:** A real-world object or concept that is distinguishable.  
   - **Strong (regular) entity:** Has its own primary key (e.g., `STUDENT`).  
   - **Weak entity:** Depends on an owner entity and lacks a full key by itself (e.g., `DEPENDENT` of `EMPLOYEE`).

2. **Entity set:** A collection of similar entities (e.g., all students).

3. **Attribute:** Property of an entity or relationship (simple, composite, single-valued, multi-valued, derived, key). Primary key attributes uniquely identify entities.

4. **Relationship:** Association among two or more entities (e.g., `STUDENT` *enrolls in* `COURSE`).

5. **Relationship set:** A set of similar relationships.

6. **Degree of relationship:** Number of participating entity types (unary, binary, ternary, N-ary).

7. **Cardinality ratio:** Maximum number of relationship instances an entity can participate in (1:1, 1:N, M:N).

8. **Participation constraint:** Whether participation is **total** (mandatory) or **partial** (optional).

9. **Keys:** Super key, candidate key, primary key (conceptual identification). Weak entities use **partial key + owner key**.

### Simple diagram (Mermaid)
```mermaid
erDiagram
    STUDENT ||--o{ ENROLLS : has
    COURSE ||--o{ ENROLLS : has
    STUDENT {
        string RollNo PK
        string Name
    }
    COURSE {
        string CourseID PK
        string Title
    }
    ENROLLS {
        string Semester
        string Grade
    }
```

### Conclusion
The ER model provides a clear graphical and conceptual way to design databases using entities, attributes, relationships, and constraints before converting to relational tables.

---


**Extra explanation:** The core ER components are entity, attribute, relationship, key, cardinality ratio, and participation constraint. Distinguish an entity type from an entity instance; likewise, distinguish a relationship type from a relationship instance. This terminology is frequently tested.

## Q4) Explain the difference between internal and logical schema. (5–6 marks)

### Introduction
In the three-schema architecture, data is described at different levels to achieve abstraction and independence. Two important levels are the **internal schema** and the **logical (conceptual) schema**.

### Logical (Conceptual) Schema
- Describes the **overall structure of the whole database** for the organization.
- Specifies entities, attributes, relationships, constraints, and security/integrity rules at a conceptual level.
- Independent of physical storage details and of many application-specific views.
- Designed by database designers/DBA from requirements.
- **Example:** Tables `Student(RollNo, Name, DeptID)`, `Department(DeptID, DName)` with keys and foreign keys.

### Internal Schema
- Describes **how data is physically stored** in the storage system.
- Includes file organization, indexes, hashing, record formats, block sizes, compression/encryption choices (implementation-dependent).
- Concerned with performance and storage efficiency.
- **Example:** `Student` stored as a heap file with a B+ tree index on `RollNo`, records in fixed-length blocks.

### Key differences (table)
| Aspect | Logical (Conceptual) Schema | Internal Schema |
|---|---|---|
| Level | Conceptual/overall view of database | Physical storage view |
| Describes | Entities, relations, constraints, semantics | Files, indexes, record layout, storage paths |
| Audience focus | Designers, DBA (logical design) | DBA, system implementers (storage) |
| Changes affect | May affect external views if not managed | Affects performance; ideally hidden by physical data independence |
| Example | ER-to-relational tables and constraints | B+ tree index on `EmpID`, clustered file |

### Conclusion
The logical schema defines *what* data exists and its meaning/constraints for the enterprise, while the internal schema defines *how* it is stored physically. Separating them supports physical data independence.

---


**Extra explanation:** The internal schema is about efficiency and storage details, while the logical schema is about meaning, structure, and constraints. The conceptual-to-internal mapping is what makes physical data independence possible.

## Q5) Explain the concept of data modelling. (5–6 marks)

### Introduction
Data modelling is the process of creating a conceptual representation of data structures, relationships, and rules for an information system. It is a foundation for database design and communication between stakeholders.

### Definition
**Data modelling** is the technique of defining and organizing data elements and how they relate to each other, producing models at different abstraction levels (conceptual, logical, physical).

### Levels of data modelling
1. **Conceptual data model:** High-level, business-oriented view (e.g., ER/EER diagrams). Focuses on entities, relationships, and constraints without DBMS details.
2. **Logical data model:** Technology-aware but DBMS-independent structure (e.g., relational schema with tables, keys, FKs). More detailed than conceptual.
3. **Physical data model:** DBMS-specific implementation details (indexes, partitions, data types, storage parameters).

### Purpose and importance
- Clarifies requirements and reduces ambiguity.
- Improves communication among users, analysts, and developers.
- Provides blueprint for database implementation.
- Helps enforce integrity, consistency, and security rules.
- Supports scalability and maintainability.

### Common data models
- **Entity-Relationship model** (conceptual)
- **Relational model** (logical)
- **Object-oriented / semi-structured models** (application-specific needs)

### Example (brief)
For a library system, conceptual modelling identifies `MEMBER`, `BOOK`, `ISSUE` and relationships; logical modelling converts to tables with primary/foreign keys; physical modelling chooses indexes on `ISBN` and `MemberID`.

### Conclusion
Data modelling systematically represents data and relationships at conceptual, logical, and physical levels, ensuring accurate, efficient, and maintainable database systems.


**Extra explanation:** Data modelling is a communication tool as well as a design tool. Conceptual models are closer to user language; logical models are closer to database implementation; physical models are closest to storage hardware and DBMS parameters.

