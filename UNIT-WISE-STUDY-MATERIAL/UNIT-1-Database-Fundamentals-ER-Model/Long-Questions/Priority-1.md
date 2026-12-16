# Unit 1 — Long Questions (Priority 1)

## Q1) Explain Generalization, Specialization and Union with suitable diagrams and examples. (5–8 marks)

### Introduction
EER models add semantic constructs to the basic ER model so real-world classification and category structures can be represented clearly.

### Generalization
Generalization is a **bottom-up** process: common features of several entity types are combined into a superclass.  
Example: `CAR(VIN,Price,MaxSpeed)` and `TRUCK(VIN,Price,Tonnage)` generalize into `VEHICLE(VIN,Price)`.

### Specialization
Specialization is a **top-down** process: a superclass is divided into subtypes with special attributes/relationships.  
Example: `EMPLOYEE(EmpID,Name,Salary)` specialized into `ENGINEER(Degree)`, `MANAGER(DeptManaged)`, and `TECHNICIAN(Skill)`.

```mermaid
flowchart TB
    E[EMPLOYEE<br/>EmpID, Name, Salary]
    E --> EN[ENGINEER<br/>Degree]
    E --> M[MANAGER<br/>DeptManaged]
    E --> T[TECHNICIAN<br/>Skill]
```

### Union / Category
A union or category is a subclass formed from the union of two or more different superclasses. Example: `OWNER` may be a `PERSON`, a `BANK`, or a `COMPANY`.

```mermaid
flowchart LR
    P[PERSON] --> O((OWNER))
    B[BANK] --> O
    C[COMPANY] --> O
```

### Constraints
- **Disjoint (d):** an entity belongs to at most one subclass; **Overlapping (o):** may belong to several.
- **Total:** every superclass entity must belong to some subclass; **Partial:** some may not.

### Conclusion
Generalization and specialization model is-a hierarchies; union models a category drawn from different superclass kinds.

**Extra explanation:** When answering this in an exam, clearly label the higher-level type as the superclass and the lower-level types as subclasses. Then state whether the hierarchy is disjoint or overlapping and total or partial. The category/union example should use superclasses of different kinds; otherwise it becomes ordinary specialization.

---

## Q2) Explain how database systems are better than traditional record-file systems. (5–8 marks)

### Introduction
Traditional file systems use application-specific files; DBMS provides integrated and controlled data management.

### Problems in record-file systems
Data redundancy, inconsistency, difficult ad-hoc access, data isolation, poor integrity enforcement, atomicity issues, concurrent access anomalies, weak security, and program–data dependence.

### DBMS advantages
- Centralized shared data with reduced duplication.
- Integrity constraints and key/foreign key enforcement.
- SQL access rather than writing a new program for each query.
- Transaction management (ACID), concurrency control, and recovery.
- Authorization, views, and backup mechanisms.
- Three-schema architecture gives data independence.

### Example
If student address appears in multiple files, a change may be applied in only one copy. A DBMS stores it once in a `Student` table and controls updates.

### Conclusion
DBMS offers correctness, sharing, security, independence, and recovery far beyond traditional file processing.

**Extra explanation:** A compact way to earn marks is to pair each file-system weakness with its DBMS remedy: duplication → centralized storage, inconsistency → controlled updates, no ad-hoc queries → SQL, no integrity → constraints, no recovery → logs/checkpoints, no concurrency control → transactions, and program dependence → schema abstraction.

---

## Q3) Explain mapping techniques: 1:1, N-ary, weak entity, subset–superset. (5–8 marks)

### Introduction
ER/EER conceptual designs are converted into relational schemas using mapping rules.

### 1:1 relationship
Add the PK of one side as a unique FK in the other side (usually the total-participation side), include relationship attributes there; alternatively merge both entities or create a separate relation.

### N-ary relationship
Create a new relation with the PKs of all participating entities as FKs plus relationship attributes. PK is normally the combination of participating keys.

### Weak entity
Create the owner relation and a weak-entity relation containing the owner PK as FK plus the weak entity’s partial key. The weak relation PK is `(owner PK + partial key)`.

### Subset–superset
Options: subclass relations `Sub(PK FK→Super, specific attrs)`, a single table with a type attribute, or merged subclass tables for total disjoint specialization.

### Conclusion
These mapping rules preserve entity identity, relationship constraints, and subclass semantics in relational tables.

**Extra explanation:** In ER-to-relational conversion, the main choices are where to place foreign keys and when to create new tables. A weak entity always inherits the owner key into its own key; an `M:N` relationship always becomes a separate table; a `1:1` relationship may be represented by a foreign key, a merged table, or a separate table depending on participation.

---

## Q4) Explain three-schema architecture and data independence. (5–8 marks)

### Architecture
- **External level:** user/application views.
- **Conceptual level:** overall logical schema (entities, relations, constraints).
- **Internal level:** physical storage view (files, indexes, record formats).

```mermaid
flowchart TB
    E1[External View 1] --> C[Conceptual Schema]
    E2[External View 2] --> C
    C --> I[Internal Schema]
    I --> D[(Stored Database)]
```

### Data independence
- **Logical data independence:** conceptual changes have minimal effect on external views/applications.
- **Physical data independence:** internal/storage changes do not affect the conceptual schema.

### Conclusion
Mappings between levels hide lower-level changes from higher levels, reducing maintenance and improving flexibility.

**Extra explanation:** To make the diagram exam-friendly, draw three horizontal bands: external views at the top, conceptual schema in the middle, and internal schema at the bottom, with mappings between adjacent levels. Add one arrow each way to show that changes at a lower level are hidden from the higher level.

---

## Q5) Explain ER model components and different types of constraints. (5–8 marks)

### Components
- **Entity / entity set:** object type / collection of objects.
- **Attributes:** simple, composite, single-valued, multi-valued, derived, key.
- **Relationships / relationship sets:** associations among entity types.
- **Keys:** superkey, candidate key, primary key; weak entities use partial key + owner key.

### Constraints
- **Domain/key constraints:** attribute domains and primary-key uniqueness/non-null.
- **Cardinality ratio:** 1:1, 1:N, M:N maximum participation.
- **Participation:** total or partial.
- **EER constraints:** disjoint/overlap and total/partial in specialization.

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLS : has
    COURSE ||--o{ ENROLLS : has
```

### Conclusion
ER components describe structure, while constraints define valid data and valid relationship instances.

**Extra explanation:** Cardinality and participation are different: cardinality ratio states maximum relationship counts (1:1, 1:N, M:N), while participation states whether all entities must join the relationship. A double line means total participation, and a double rectangle/diamond signals weak entity/identifying relationship.
