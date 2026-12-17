# Unit 1 — Long Questions (Priority 2)

## Q1) What is Information? Explain data redundancy, data inconsistency, data integrity and program-data independence. (5–6 marks)

### Introduction
Data and information are central to database systems. Poor data management leads to redundancy, inconsistency, and integrity problems. A DBMS aims to provide correct, consistent, and independently accessible data by centralizing description and control in a schema.

### Definition of Information
**Data** are raw facts (e.g., `101`, `Riya`, `85`) with no inherent meaning on their own. **Information** is processed/organized data that is meaningful and useful for decision-making (e.g., "Student Riya (Roll 101) scored 85 marks in DBMS"). In short, information = data + context/processing. The same data can yield different information depending on how it is organized and interpreted, so the transformation from data to information is what gives a database its value.

### Data Redundancy
**Data redundancy** means the same data is stored in multiple places/files.
- **Example:** A student's address stored in admission records, library records, and hostel records.
- **Problems:** Wasted storage, higher update cost (the change must be made in every copy), and risk of inconsistency if one copy is missed.
- **Note:** Redundancy is not always accidental — controlled redundancy such as indexes and replicated copies is used deliberately for performance and availability. The problem is *uncontrolled* duplication in application-specific files.

### Data Inconsistency
**Data inconsistency** occurs when different copies of the same data do not match.
- **Example:** Updated phone number in one file but old number remains in another file.
- **Cause:** Usually redundancy combined with poor control over updates.
- **Consequence:** Users cannot trust the data; reports produced from different copies disagree. A DBMS prevents this by storing each fact once and updating it centrally inside a transaction.

### Data Integrity
**Data integrity** means data is accurate, valid, and consistent according to defined rules or constraints.
- Types (common): **entity integrity** (primary key is unique and not null), **referential integrity** (foreign key values match an existing primary key or are null), **domain integrity** (values come from the allowed type/range), and **user-defined constraints** (business rules such as salary ≥ 0).
- **Example:** `RollNo` must be unique; `DeptID` in `Student` must exist in `Department`.
- Integrity is enforced by the DBMS on every insert, update, and delete, so invalid states are rejected regardless of which application issued the operation.

### Program–Data Independence
**Program–Data independence** means application programs do not depend on the physical storage structure or on certain logical changes to data. It has two forms:
- **Physical data independence:** change storage (indexing, file organization, block size) without changing the conceptual/logical schema and applications. This is easier to achieve.
- **Logical data independence:** change the conceptual schema (e.g., add an attribute or split a table) with minimal impact on external views and applications. This is harder because applications often reference the logical structure directly.
- DBMS provides this through the **three-schema architecture** (external, conceptual, internal levels) and the mappings between them: a change at one level is absorbed by changing the mapping to the next level rather than rewriting programs.

### Relationship among the four concepts
The four terms are connected: redundancy creates duplicate copies, inconsistency makes those copies disagree, integrity rules keep values valid, and program–data independence protects programs when storage or schema changes. A well-designed DBMS addresses all four together rather than separately.

### Conclusion
Information gives meaning to data. Redundancy and inconsistency harm reliability; integrity rules protect correctness; program–data independence reduces maintenance effort when data structures evolve.

**Extra explanation:** Information becomes useful only after data is given context and processed. In an exam answer, connect the four database problems explicitly as described above. Give one concrete example for each and note which mechanism in a DBMS solves it — controlled storage, transactions, constraints, and schema mappings respectively.

---

## Q2) Explain different types of attributes in ER diagrams with examples. (5–6 marks)

### Introduction
Attributes describe properties of entities or relationships in an ER model. Correct classification matters because each type is represented differently in an ER diagram and mapped differently to relational tables. Misclassifying an attribute leads to redundant columns or lost information.

### Types of attributes (with examples)

1. **Simple (Atomic) attribute:** Cannot be divided further into meaningful components.
   - Example: `Age`, `RollNo`, `Salary`.

2. **Composite attribute:** Can be divided into smaller meaningful subparts.
   - Example: `Name` → `FirstName`, `MiddleName`, `LastName`.
   - Example: `Address` → `Street`, `City`, `PIN`.
   - Composite attributes are drawn with nested ovals. In relational mapping, only the simple sub-attributes become columns; the composite attribute itself is not stored.

3. **Single-valued attribute:** Has a single value for an entity instance.
   - Example: `DateOfBirth`, `EmpID`. This is the default assumption for most attributes.

4. **Multi-valued attribute:** Can have multiple values for the same entity.
   - Example: `PhoneNumbers` for a person, `Skills` for an employee.
   - Drawn with a double oval. In relational mapping, it is usually converted to a **separate table** with the entity key plus one value per row, e.g., `StudentPhone(RollNo, Phone)`, to avoid repeating the entity row or using non-atomic cells.

5. **Derived attribute:** Value can be computed from other attributes or stored data rather than stored directly.
   - Example: `Age` derived from `DateOfBirth`; `TotalMarks` derived from subject marks.
   - Often not stored physically (shown by a dashed oval) to avoid redundancy and inconsistency when the source data changes. It can be computed on demand or maintained as a computed column.

6. **Key attribute:** Uniquely identifies an entity instance.
   - Example: `EmpID` for `EMPLOYEE`, `RollNo` for `STUDENT`.
   - Underlined in ER diagrams. An entity may have a **composite key** (several attributes together, e.g., `(RollNo, Semester)`), and it may have multiple candidate keys, one of which is chosen as primary.

### Null values and attribute domains
An entity may have no value for an optional attribute; this is represented as NULL. Each attribute also has a domain — the set of permitted values or its data type — which constrains what can be stored. Domains are part of the schema and are enforced by the DBMS.

### Example (textual ER note)
`STUDENT(RollNo [key], Name [composite], DOB, Age [derived], Phone [multi-valued])`.
Mapping to relations: `Student(RollNo, FirstName, MiddleName, LastName, DOB)` and `StudentPhone(RollNo, Phone)`. `Age` is computed from `DOB` and is not stored as a column.

### Conclusion
ER attributes are classified as simple/composite, single/multi-valued, derived, and key attributes. This classification guides constraints and relational mapping — especially composite, multi-valued, and derived handling.

**Extra explanation:** Attribute classification helps mapping. Composite attributes become multiple columns, multi-valued attributes usually become a separate relation, derived attributes may be computed instead of stored, and key attributes identify entity instances. Always give one example for each type; diagrams with the correct oval notation (double for multi-valued, dashed for derived, nested for composite, underlined for key) earn presentation marks.

---

## Q3) What is an Entity-Relationship model? Explain its components. (5–6 marks)

### Introduction
The Entity-Relationship (ER) model is a high-level conceptual data model used to design databases. It describes the data requirements of an application in terms of entities, relationships, and attributes, independent of any particular DBMS or storage details. Its graphical notation makes it a communication tool between designers and users.

### Definition
An **Entity-Relationship model** represents real-world objects (entities) and their associations (relationships) along with their properties (attributes), independent of any specific DBMS implementation. It was proposed by Chen in 1976 and later extended to EER with superclass/subclass and category constructs.

### Main components

1. **Entity:** A real-world object or concept that is distinguishable from others.
   - **Strong (regular) entity:** Has its own primary key (e.g., `STUDENT`).
   - **Weak entity:** Depends on an owner entity and lacks a full key by itself (e.g., `DEPENDENT` of `EMPLOYEE`); its key combines the owner key with a partial key.

2. **Entity set:** A collection of similar entities (e.g., all students). An entity *type* is the schema; an entity *instance* is one particular member.

3. **Attribute:** Property of an entity or relationship (simple, composite, single-valued, multi-valued, derived, key). Primary key attributes uniquely identify entities.

4. **Relationship:** Association among two or more entities (e.g., `STUDENT` *enrolls in* `COURSE`). A relationship can also have its own attributes, such as `Grade` on enrolment.

5. **Relationship set:** A set of similar relationships, analogous to an entity set.

6. **Degree of relationship:** Number of participating entity types (unary/recursive, binary, ternary, N-ary). Binary is the most common.

7. **Cardinality ratio:** Maximum number of relationship instances an entity can participate in (1:1, 1:N, M:N).

8. **Participation constraint:** Whether participation is **total** (mandatory) or **partial** (optional).

9. **Keys:** Superkey, candidate key, primary key (conceptual identification). Weak entities use **partial key + owner key**.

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

Here `ENROLLS` is a relationship with its own attributes, linking students and courses with M:N cardinality. Note the distinction: `STUDENT` and `COURSE` are entity types, while `ENROLLS` is a relationship type.

### Strengths and limitations
The ER model is close to human reasoning, easy to draw, and independent of implementation, which makes it ideal for requirements gathering. Its limitations are that it has no formal query language and no standard notation (several diagrammatic conventions exist), and complex constraints may be hard to express graphically.

### Conclusion
The ER model provides a clear graphical and conceptual way to design databases using entities, attributes, relationships, and constraints before converting to relational tables.

**Extra explanation:** The core ER components are entity, attribute, relationship, key, cardinality ratio, and participation constraint. Distinguish an entity type from an entity instance; likewise, distinguish a relationship type from a relationship instance. This terminology is frequently tested. If asked for components, also mention the degree of a relationship and relationship attributes, which are often overlooked.

---

## Q4) Explain the difference between internal and logical schema. (5–6 marks)

### Introduction
In the three-schema architecture, data is described at different levels to achieve abstraction and independence. Two important levels are the **internal schema** and the **logical (conceptual) schema**. Separating them is what allows the same logical database to be implemented with different storage structures without changing applications.

### Logical (Conceptual) Schema
- Describes the **overall structure of the whole database** for the organization.
- Specifies entities, attributes, relationships, constraints, and security/integrity rules at a conceptual level.
- Independent of physical storage details and of application-specific views — it is the community view shared by all users.
- Designed by database designers and the DBA from requirements.
- **Example:** Tables `Student(RollNo, Name, DeptID)`, `Department(DeptID, DName)` with keys and foreign keys.
- Changes to it are governed by logical data independence: external views should ideally be insulated from them.

### Internal Schema
- Describes **how data is physically stored** in the storage system.
- Includes file organization, indexes, hashing, record formats, block sizes, compression/encryption choices (implementation-dependent).
- Concerned with performance and storage efficiency rather than meaning.
- **Example:** `Student` stored as a heap file with a B+ tree index on `RollNo`, records packed into fixed-length blocks.
- Changes to it are hidden by physical data independence — neither the conceptual schema nor applications need to change.

### Key differences (table)
| Aspect | Logical (Conceptual) Schema | Internal Schema |
|---|---|---|
| Level | Conceptual/overall view of database | Physical storage view |
| Describes | Entities, relations, constraints, semantics | Files, indexes, record layout, storage paths |
| Focus | What data exists and its meaning | How data is stored and accessed efficiently |
| Audience focus | Designers, DBA (logical design) | DBA, system implementers (storage) |
| Changes affect | May affect external views if not managed | Affects performance; ideally hidden by physical data independence |
| Example | ER-to-relational tables and constraints | B+ tree index on `EmpID`, clustered file |

### The mapping between them
The conceptual-to-internal mapping translates logical requests (e.g., "find a student by RollNo") into physical operations (e.g., traverse the B+ tree to a block). When the index or file organization changes, only this mapping is updated. This is exactly the mechanism of physical data independence and is why the two schemas must be kept distinct.

### Conclusion
The logical schema defines *what* data exists and its meaning/constraints for the enterprise, while the internal schema defines *how* it is stored physically. Separating them supports physical data independence and allows performance tuning without changing the logical design.

**Extra explanation:** The internal schema is about efficiency and storage details, while the logical schema is about meaning, structure, and constraints. The conceptual-to-internal mapping is what makes physical data independence possible. In an exam, give one example of a change at each level and state which higher level remains unaffected — that demonstrates the independence concept, not just definitions.

---

## Q5) Explain the concept of data modelling. (5–6 marks)

### Introduction
Data modelling is the process of creating a conceptual representation of data structures, relationships, and rules for an information system. It is a foundation for database design and a communication tool between stakeholders who may not share a technical vocabulary.

### Definition
**Data modelling** is the technique of defining and organizing data elements and how they relate to each other, producing models at different abstraction levels (conceptual, logical, physical). A good model captures the meaning of data, the constraints on it, and the ways it will be used.

### Levels of data modelling
1. **Conceptual data model:** High-level, business-oriented view (e.g., ER/EER diagrams). Focuses on entities, relationships, and constraints without DBMS details. It answers "what information does the organization need?" and is understandable by users.
2. **Logical data model:** Technology-aware but DBMS-independent structure (e.g., relational schema with tables, keys, FKs, normal forms). More detailed than conceptual. It answers "how will the information be structured?" and can be implemented in many relational DBMS products.
3. **Physical data model:** DBMS-specific implementation details (indexes, partitions, data types, storage parameters, file organization). It answers "how will it be stored and accessed efficiently?" and depends on the chosen product and hardware.

### Purpose and importance
- Clarifies requirements and reduces ambiguity before implementation.
- Improves communication among users, analysts, and developers through a common diagram or schema.
- Provides a blueprint for database implementation and documentation.
- Helps enforce integrity, consistency, and security rules by stating them explicitly.
- Supports scalability and maintainability because changes can be made at the right abstraction level.
- Reduces rework: errors found in a conceptual model are far cheaper to fix than errors in a populated database.

### Common data models
- **Entity-Relationship model** (conceptual)
- **Relational model** (logical)
- **Object-oriented / object-relational models** for complex data types
- **Semi-structured and NoSQL models** (document, key-value, graph, column-family) for big-data and web applications
- **Hierarchical and network models** (older, historically important)

### Example (brief)
For a library system, conceptual modelling identifies `MEMBER`, `BOOK`, `ISSUE` and their relationships; logical modelling converts these to tables such as `Book(ISBN, Title, AuthorID)` and `Issue(MemberID, ISBN, IssueDate, ReturnDate)` with primary and foreign keys; physical modelling chooses a B+ tree index on `ISBN`, a hash index on `MemberID`, and a suitable file organization.

### Relationship to the three-schema architecture
The three modelling levels correspond closely to the conceptual, logical, and internal (plus external) levels of the three-schema architecture. Conceptual modelling produces the conceptual schema, logical modelling refines it into relations, and physical modelling realizes it in the internal schema.

### Conclusion
Data modelling systematically represents data and relationships at conceptual, logical, and physical levels, ensuring accurate, efficient, and maintainable database systems.

**Extra explanation:** Data modelling is a communication tool as well as a design tool. Conceptual models are closer to user language; logical models are closer to database implementation; physical models are closest to storage hardware and DBMS parameters. Always give an example at each level — the library example above is a compact way to show all three in one answer.
