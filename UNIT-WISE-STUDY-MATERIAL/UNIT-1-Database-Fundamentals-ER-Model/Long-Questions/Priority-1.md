# Unit 1 — Long Questions (Priority 1)

## Q1) Explain Generalization, Specialization and Union with suitable diagrams and examples. (5–8 marks)

### Introduction
The basic ER model represents entities, attributes, and relationships, but it cannot express classification structures that are common in real-world data. EER (Extended Entity-Relationship) models add semantic constructs such as superclass/subclass relationships, specialization, generalization, and categories (union types). These constructs make a design easier to read and let us state constraints such as "an employee is either an engineer or a manager, but not both."

### Generalization
Generalization is a **bottom-up** process: common features of several entity types are combined into a superclass. The subtypes keep only the attributes specific to them, and common attributes are moved up to the superclass. This reduces duplication and highlights shared structure.

Example: `CAR(VIN,Price,MaxSpeed)` and `TRUCK(VIN,Price,Tonnage)` generalize into `VEHICLE(VIN,Price)`. Both subtypes inherit `VIN` and `Price`, while `MaxSpeed` and `Tonnage` remain local. Every vehicle entity is also a car or a truck — an **is-a** relationship.

### Specialization
Specialization is a **top-down** process: a superclass is divided into subtypes with special attributes or relationships. It starts from a general type and defines more specific types beneath it.

Example: `EMPLOYEE(EmpID,Name,Salary)` specialized into `ENGINEER(Degree)`, `MANAGER(DeptManaged)`, and `TECHNICIAN(Skill)`. Each subtype inherits `EmpID`, `Name`, and `Salary` and adds its own distinguishing attribute. Subtypes may also participate in relationships that do not apply to the superclass — for example, only MANAGER *manages* a DEPARTMENT.

```mermaid
flowchart TB
    E[EMPLOYEE<br/>EmpID, Name, Salary]
    E --> EN[ENGINEER<br/>Degree]
    E --> M[MANAGER<br/>DeptManaged]
    E --> T[TECHNICIAN<br/>Skill]
```

Generalization and specialization are two views of the same hierarchy: bottom-up versus top-down design. The resulting structure is called an is-a hierarchy or superclass/subclass relationship.

### Union / Category
A union or category is a subclass formed from the **union of two or more different superclasses**. A member of the category must belong to one of the participating superclasses, but those superclasses need not share a common type. This is different from specialization, where all subclasses come from a single superclass.

Example: `OWNER` may be a `PERSON`, a `BANK`, or a `COMPANY`. An owner is not a subtype of one common superclass; it is a category collecting entities from three unrelated types. Union is drawn with a circle (`∪`) connecting the superclasses to the category.

```mermaid
flowchart LR
    P[PERSON] --> O((OWNER))
    B[BANK] --> O
    C[COMPANY] --> O
```

### Constraints on specialization/generalization
- **Disjoint (d):** an entity belongs to at most one subclass; **Overlapping (o):** an entity may belong to several subclasses. Example: EMPLOYEE as ENGINEER or MANAGER is usually disjoint; a PERSON as STUDENT and EMPLOYEE is overlapping.
- **Total:** every superclass entity must belong to at least one subclass; **Partial:** some entities may belong to none. Example: every VEHICLE must be a CAR or TRUCK (total), while every EMPLOYEE need not be an ENGINEER, MANAGER, or TECHNICIAN (partial).
- These constraints are shown with `d`/`o` and single/double lines in EER diagrams and directly affect how the hierarchy is mapped to tables.

### Mapping note
A total disjoint specialization can often be mapped to a single table with a type attribute, whereas a partial or overlapping hierarchy is usually mapped with one table per subclass plus a table for the superclass, using the superclass key as a foreign key.

### Conclusion
Generalization and specialization model is-a hierarchies; union models a category drawn from different superclass kinds. Disjoint/overlapping and total/partial constraints define exactly which entities belong to which subtypes and guide relational mapping.

**Extra explanation:** When answering this in an exam, clearly label the higher-level type as the superclass and the lower-level types as subclasses. Then state whether the hierarchy is disjoint or overlapping and total or partial. The category/union example should use superclasses of different kinds; otherwise it becomes ordinary specialization. Draw the diagrams and annotate them with the constraint letters for full marks.

---

## Q2) Explain how database systems are better than traditional record-file systems. (5–8 marks)

### Introduction
Traditional file systems use application-specific files; each program defines and manages its own data files using its own code. A DBMS provides integrated and controlled data management through a shared schema, a query language, and services such as transaction management and recovery. The differences matter most when many users and programs need the same data.

### Problems in record-file systems
- **Data redundancy:** The same fact is repeated in several files, because each application keeps its own copy.
- **Data inconsistency:** Different copies drift apart when only some are updated.
- **Difficulty in ad-hoc access:** Every new query requires writing a new program; there is no general-purpose query language.
- **Data isolation:** Data is scattered in different files and formats, making it hard to retrieve related information.
- **Poor integrity enforcement:** Rules are embedded in application code and can be bypassed or duplicated inconsistently.
- **Atomicity problems:** A failure in the middle of an update can leave data half-changed with no automatic rollback.
- **Concurrent access anomalies:** Two users updating the same record simultaneously can produce lost updates or inconsistent results.
- **Weak security:** Access control is difficult when many programs read files directly.
- **Program–data dependence:** Changing a file structure requires changing every program that reads it.

### DBMS advantages
- Centralized shared data with reduced duplication and controlled updates.
- Integrity constraints and key/foreign key enforcement declared once in the schema.
- SQL access rather than writing a new program for each query, including ad-hoc queries by end users.
- Transaction management (ACID), concurrency control, and recovery using logs and checkpoints.
- Authorization, views, and backup/recovery mechanisms for security and resilience.
- Three-schema architecture gives logical and physical data independence.
- Efficient access structures (indexes, query optimization) that application programs need not implement.

### Example
If a student address appears in admission, library, and hostel files, a change may be applied in only one copy, leaving the others stale. A DBMS stores the address once in a `Student` table, and all other modules reference `RollNo`. One controlled update is visible everywhere, and a foreign key prevents references to non-existent students.

### Pairing weaknesses with remedies

| File-system weakness | DBMS remedy |
|---|---|
| Duplicated data | Centralized shared database |
| Inconsistent copies | Controlled updates via transactions |
| No easy ad-hoc query | SQL and query optimizer |
| Integrity in code | Declarative constraints |
| No recovery | Logging, checkpoints, rollback |
| Uncontrolled concurrency | Locking and isolation levels |
| Program–data dependence | Three-schema abstraction |

### Conclusion
DBMS offers correctness, sharing, security, independence, and recovery far beyond traditional file processing. The central idea is that data is described once in a schema and managed by a common system rather than by individual application programs.

**Extra explanation:** A compact way to earn marks is to pair each file-system weakness with its DBMS remedy, as in the table above. Examiners look for concrete mechanisms (constraints, logs, locks, views, mappings), not just the claim that a DBMS is "better." Close with the observation that the cost is added complexity and overhead, which is why file processing is still used for simple, single-purpose data.

---

## Q3) Explain mapping techniques: 1:1, N-ary, weak entity, subset–superset. (5–8 marks)

### Introduction
ER/EER conceptual designs are converted into relational schemas using mapping rules. Each rule decides where foreign keys go, whether a new table is needed, and how keys are formed. Correct mapping preserves entity identity, relationship constraints, and subclass semantics in tables.

### 1:1 relationship
Add the PK of one side as a **unique FK** in the other side, usually the side with total participation so that every entity has a value for the key. Include relationship attributes in the same table. Alternatively, merge both entities into a single relation when participation is total on both sides, or create a separate relation with both keys when participation is partial on both sides.

Example: `DEPT(DeptID, DName)` and `EMPLOYEE(EmpID, Name)` with a "manages" 1:1 relationship. Store `DeptID` as a UNIQUE FK in `EMPLOYEE` (or store `MgrEmpID` in `DEPT`), and keep the relationship attribute `Since` there. The UNIQUE constraint enforces the "at most one" rule.

### 1:N relationship (for contrast)
Store the PK of the "one" side as a foreign key in the relation for the "many" side, and place relationship attributes there. Example: `Student(RollNo, ..., DeptID)` where `DeptID` references `Department`. No new table is needed.

### M:N relationship (for contrast)
Create a **new relation** whose primary key is the combination of both participating PKs, plus any relationship attributes. Example: `Enroll(RollNo, CID, Grade, Semester)`.

### N-ary relationship
Create a new relation with the PKs of **all** participating entities as FKs plus relationship attributes. The PK is normally the combination of all participating keys.

Example: a ternary `SUPPLIER–PART–PROJECT` relationship becomes `Supply(SupplierID, PartID, ProjectID, Quantity)` with primary key `(SupplierID, PartID, ProjectID)`. Without such a table, the relationship cannot be represented without ambiguity.

### Weak entity
Create the owner relation and a weak-entity relation containing the owner PK as FK plus the weak entity's **partial key** (discriminator). The weak relation's PK is `(owner PK + partial key)`.

Example: `EMPLOYEE(EmpID, Name)` and weak `DEPENDENT` with partial key `DepName` become `Dependent(EmpID, DepName, Age, ..., PRIMARY KEY(EmpID, DepName), FOREIGN KEY(EmpID) REFERENCES EMPLOYEE)`. A dependent is identified only relative to an employee, and deleting the employee cascades to its dependents.

### Subset–superset (EER specialization)
Three common options:
1. **One table per subclass:** `Sub(PK FK→Super, specific attrs)` plus a superclass table. Best for partial or overlapping hierarchies; requires a join to fetch inherited attributes.
2. **Single table with a type attribute:** one table for the whole hierarchy with all attributes plus a discriminator column and NULLs for non-applicable attributes. Best for total disjoint hierarchies with few subclass-specific attributes; avoids joins but wastes space.
3. **Merged subclass tables for total disjoint specialization:** store only subclass-specific attributes plus the inherited key in one table, with no separate superclass table, when every superclass entity belongs to exactly one subclass.

### Conclusion
These mapping rules preserve entity identity, relationship constraints, and subclass semantics in relational tables: 1:1 uses a unique FK or merge, N-ary and M:N use new tables, weak entities inherit the owner key, and subclass mappings trade joins against NULL storage.

**Extra explanation:** In ER-to-relational conversion, the main choices are where to place foreign keys and when to create new tables. A weak entity always inherits the owner key into its own key; an `M:N` relationship always becomes a separate table; a `1:1` relationship may be represented by a foreign key, a merged table, or a separate table depending on participation. Always state the resulting relation schemas with PK and FK underlined or labelled — that is where most marks are awarded.

---

## Q4) Explain three-schema architecture and data independence. (5–8 marks)

### Introduction
The three-schema architecture (ANSI/SPARC) organizes a database system into three levels of abstraction so that users see only the data they need while internal implementation details stay hidden. Mappings between adjacent levels translate requests and changes, which is what makes data independence possible.

### Architecture

- **External level (view level):** describes the part of the database visible to a particular user or application. Multiple views can exist for the same database, showing only relevant attributes and hiding restricted data. Example: a student sees their own marks; a registrar sees all student records.
- **Conceptual level (logical level):** describes the overall logical structure of the whole database — entities, relationships, data types, constraints, and security rules. It is independent of any one user view and of physical storage. Example: the complete set of relational schemas and their FKs.
- **Internal level (physical level):** describes how data is physically stored — file organization, record formats, block sizes, indexes, hashing, compression, and encryption. It is closest to the storage hardware.

```mermaid
flowchart TB
    E1[External View 1] --> C[Conceptual Schema]
    E2[External View 2] --> C
    C --> I[Internal Schema]
    I --> D[(Stored Database)]
```

Requests flow downward: an external view is mapped to the conceptual schema, which is mapped to the internal schema, which accesses the stored database. Results flow upward through the same mappings.

### Data independence
- **Logical data independence:** the ability to change the conceptual schema without changing external views or application programs. Example: adding a new attribute or splitting a table should not break a view that does not use it. This is harder to achieve because applications often depend on the logical structure.
- **Physical data independence:** the ability to change the internal schema without changing the conceptual schema or applications. Example: adding a B+ tree index, changing file organization from heap to clustered, or moving data to another disk leaves the logical schema unchanged. This is easier to achieve and is the main benefit of the architecture.

### Role of mappings
Mappings define the correspondence between levels. When the internal schema changes, only the conceptual-to-internal mapping must be updated; the conceptual and external levels stay the same. When the conceptual schema changes, only the external-to-conceptual mapping must be adjusted. Without mappings, every application would have to know physical details, and any change would require rewriting all programs.

### Comparison

| Aspect | Logical independence | Physical independence |
|---|---|---|
| Level changed | Conceptual schema | Internal schema |
| Affected mapping | External-to-conceptual | Conceptual-to-internal |
| Typical change | Add attribute, split/merge relations | Add index, change file organization |
| Difficulty | Harder | Easier |

### Conclusion
Mappings between levels hide lower-level changes from higher levels, reducing maintenance and improving flexibility. The architecture is the mechanism that delivers both forms of data independence.

**Extra explanation:** To make the diagram exam-friendly, draw three horizontal bands: external views at the top, conceptual schema in the middle, and internal schema at the bottom, with mappings between adjacent levels. Add one arrow each way to show that changes at a lower level are hidden from the higher level. Name the two mappings explicitly — external/conceptual and conceptual/internal — and give one example change for each independence type.

---

## Q5) Explain ER model components and different types of constraints. (5–8 marks)

### Introduction
The Entity-Relationship model is a high-level conceptual model used to describe the structure of a database graphically before implementation. It defines what data exists, how pieces are connected, and which combinations are legal. Its components describe structure; its constraints describe valid data and valid relationship instances.

### Components

- **Entity / entity set:** an entity is a distinguishable real-world object or concept (e.g., a particular student); an entity set is a collection of similar entities (e.g., all students). Entity types are drawn as rectangles.
- **Attributes:** properties of an entity or relationship. They may be **simple** (atomic), **composite** (divisible into subparts like Name → FirstName, LastName), **single-valued**, **multi-valued** (several phone numbers), **derived** (Age from DateOfBirth, drawn dashed), or **key** attributes (uniquely identify an entity, underlined).
- **Relationships / relationship sets:** an association among two or more entity types (e.g., STUDENT *enrolls in* COURSE), drawn as diamonds. A relationship set is a collection of similar relationships.
- **Degree of a relationship:** the number of participating entity types — unary (recursive), binary, ternary, or N-ary.
- **Keys:** superkey, candidate key, primary key. Weak entities have no full key of their own and use a partial key (discriminator) combined with the owner's key.

### Constraints

- **Domain constraints:** each attribute value must belong to its declared domain (type/range), e.g., Age is an integer between 0 and 120.
- **Key constraints:** a primary key uniquely identifies each entity and cannot be NULL; no two entities may share a key value.
- **Cardinality ratio:** the maximum number of relationship instances an entity can participate in — 1:1, 1:N, or M:N. Example: one DEPARTMENT has many STUDENTs (1:N); a STUDENT enrols in many COURSEs and a COURSE has many STUDENTs (M:N).
- **Participation constraint:** whether every entity must participate. **Total** participation (mandatory, double line) means all entities must appear in the relationship; **partial** participation (single line) means some may not. Example: every STUDENT must belong to a DEPARTMENT (total), but not every STUDENT must be a class representative (partial).
- **EER constraints:** in specialization/generalization, **disjoint** vs **overlapping** and **total** vs **partial** determine subclass membership.
- **Weak entity constraint:** a weak entity depends on an identifying owner relationship for its existence and identity, shown with a double rectangle and double diamond.

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLS : has
    COURSE ||--o{ ENROLLS : has
```

In this diagram `||--o{` means a STUDENT may have zero or many ENROLLS rows, and each ENROLLS belongs to exactly one STUDENT and one COURSE — cardinality and participation together.

### Why constraints matter
Constraints eliminate invalid database states before they occur. They guide the ER-to-relational mapping decisions (where foreign keys go, whether a new table is needed) and are enforced later by SQL constraints in the relational schema.

### Conclusion
ER components describe structure, while constraints define valid data and valid relationship instances. Together they form a complete conceptual specification that can be translated systematically into relational tables.

**Extra explanation:** Cardinality and participation are different: cardinality ratio states maximum relationship counts (1:1, 1:N, M:N), while participation states whether all entities must join the relationship. A double line means total participation, and a double rectangle/diamond signals weak entity/identifying relationship. When asked for "constraints," list both the structural ones (key, cardinality, participation) and the value-level ones (domain), with one example each.
