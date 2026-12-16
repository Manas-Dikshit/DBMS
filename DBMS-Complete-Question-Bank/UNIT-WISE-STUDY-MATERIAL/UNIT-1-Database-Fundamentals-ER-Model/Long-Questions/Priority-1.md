# Unit 1 — Long Questions (Priority 1)

## Q1) Explain Generalization, Specialization and Union with suitable diagrams and examples. (5–8 marks)

### Introduction
In Enhanced ER (EER) modeling, real-world entities may share common features or be divided into meaningful subgroups. EER provides constructs such as **generalization**, **specialization**, and **union (category)** to represent these relationships clearly and reduce redundancy in design.

### Definitions
- **Generalization**: A bottom-up process where multiple lower-level entity types with common attributes/relationships are combined into a higher-level entity type.
- **Specialization**: A top-down process where a higher-level entity type is divided into lower-level subtypes based on distinguishing characteristics.
- **Union (Category)**: A subclass that is a subset of the union of two or more superclasses (different entity types), used when a subclass may belong to any one of several superclasses.

### Detailed explanation
#### Generalization (bottom-up)
If `CAR` and `TRUCK` share attributes like `VehicleID`, `RegistrationNo`, `Price`, generalization creates a superclass `VEHICLE` holding common attributes. Subtypes keep their specific attributes (e.g., `MaxSpeed` for `CAR`, `Tonnage` for `TRUCK`).

#### Specialization (top-down)
If `EMPLOYEE` has subgroups such as `ENGINEER`, `MANAGER`, `TECHNICIAN`, specialization defines these subtypes under `EMPLOYEE`. Each subtype can have specific attributes (e.g., `Degree` for `ENGINEER`) and specific relationships.

#### Union / Category
A category represents a subclass whose members are drawn from **different** superclasses. Example: `OWNER` may be a `PERSON`, a `BANK`, or a `COMPANY`. So `OWNER` is a category that is the union of those superclasses (a single owner entity is related to one of those superclass types in that modeling view).

### Diagrams
#### Generalization (conceptual)
```mermaid
erDiagram
    VEHICLE {
        string VehicleID PK
        string RegistrationNo
        float Price
    }
    CAR {
        float MaxSpeed
    }
    TRUCK {
        float Tonnage
    }
    VEHICLE ||--o| CAR : "is-a (specialized view)"
    VEHICLE ||--o| TRUCK : "is-a (specialized view)"
```
*Note:* In textbook EER notation, a circle with “d” (disjoint) or “o” (overlapping) and subclass lines is common; the diagram above shows the logical is-a structure.

#### Specialization (top-down)
```mermaid
flowchart TB
    E[EMPLOYEE<br/>EmpID, Name, Salary]
    EN[ENGINEER<br/>Degree]
    M[MANAGER<br/>DeptManaged]
    T[TECHNICIAN<br/>SkillLevel]
    E --> EN
    E --> M
    E --> T
```

#### Union (Category) example (OWNER)
```mermaid
flowchart LR
    P[PERSON<br/>SSN, Name]
    B[BANK<br/>BankCode, Name]
    C[COMPANY<br/>RegNo, Name]
    O((OWNER<br/>Category))
    P --> O
    B --> O
    C --> O
```

### Constraints (important for exams)
- **Disjointness**: `disjoint (d)` means an entity can belong to at most one subclass; `overlapping (o)` means it may belong to more than one.
- **Completeness (participation)**: `total` means every superclass entity must be in some subclass; `partial` means some may not belong to any subclass.

### Advantages
- Reduces redundancy by factoring common attributes.
- Improves clarity and semantic accuracy.
- Supports inheritance-like structure in design.
- Category models roles that come from different kinds of entities.

### Conclusion
Generalization and specialization are inverse design processes for is-a hierarchies, while union/category models a subclass formed from the union of different superclasses. Correct use of disjoint/overlap and total/partial constraints is essential for accurate EER design.

---

## Q2) Explain how database systems are better than traditional record-file systems. (5–8 marks)

### Introduction
Traditional file-processing systems store data in separate application files. Database Management Systems (DBMS) provide centralized, controlled, and integrated data management. For exams, emphasize problems of file systems and how DBMS solves them.

### Detailed explanation
In file systems, each application may have its own files, formats, and programs. This leads to duplication and inconsistency. A DBMS stores data in a shared database with schemas, constraints, and a DBMS software layer that manages access, security, and recovery.

### Key disadvantages of traditional file systems
1. **Data redundancy**: Same data stored in multiple files (e.g., student address in admission file and library file).
2. **Data inconsistency**: Copies may not match after updates.
3. **Difficulty in access**: New queries may require new programs.
4. **Data isolation**: Data scattered in different formats/files.
5. **Integrity problems**: Hard to enforce rules (e.g., age > 0) consistently.
6. **Atomicity problems**: Failures during multi-step updates can leave partial results.
7. **Concurrent access anomalies**: Uncontrolled simultaneous updates cause lost updates/inconsistencies.
8. **Security problems**: Hard to enforce fine-grained access control.
9. **Program–data dependence**: Changing file structure often requires changing application programs.

### How DBMS is better (advantages)
1. **Reduced redundancy and improved consistency**: Centralized data with controlled updates.
2. **Improved data sharing**: Multiple users/applications access the same database under policies.
3. **Improved data access**: Query languages (SQL) allow flexible retrieval without writing new programs for every need.
4. **Data integrity enforcement**: Constraints (keys, checks, referential integrity) enforced by DBMS.
5. **Security and authorization**: User roles, privileges, views restrict access.
6. **Backup and recovery**: Mechanisms to restore data after crashes/failures.
7. **Concurrency control**: Transactions and locking/protocols manage simultaneous access.
8. **Data abstraction and independence**: Schemas separate logical view from physical storage (see three-schema architecture).
9. **Standards and administration**: DBA manages performance, security, tuning.

### Example
In a university file system, `Student` details may appear in `fees.txt`, `hostel.txt`, and `exam.txt`. Changing a phone number means updating multiple files (risking inconsistency). In a DBMS, `Student` is one table; updates happen once and constraints/policies apply centrally.

### Conclusion
DBMS provides integrated, secure, consistent, and efficient data management compared to traditional file systems, which suffer from redundancy, inconsistency, poor integrity, weak security, and high maintenance cost.

---

## Q3) Explain the mapping techniques used to convert ER/EER diagrams into relational schemas: Mapping of 1:1 relationship types, Mapping of N-ary relationship, Mapping of weak entity type, Mapping of Subset-Superset. (5–8 marks)

### Introduction
ER/EER diagrams are conceptual designs. To implement them in a relational DBMS, we convert entities, attributes, and relationships into relations (tables) using standard mapping rules.

### 1) Mapping of 1:1 relationship types
Let relationship `R` connect entity sets `A` and `B` (1:1). Options:
- **Option A (Foreign key in one side):** Choose the side with total participation if possible. Add the primary key of the other entity as a **foreign key** (and often unique) in that relation. Include relationship attributes in that same relation.
- **Option B (Merged relation):** If both sides have total participation in a 1:1 relationship, merge `A` and `B` into a single relation containing attributes of both plus relationship attributes.
- **Option C (Separate relation):** Create a new relation `R(PK_A, PK_B, relation_attributes)` with both keys as foreign keys; make one of them (or a chosen key) the primary key depending on participation (often both unique).

**Example:** `MANAGES` between `DEPARTMENT` (total participation in some designs) and `EMPLOYEE` (1:1 in that role): add `EmpID` as foreign key (unique) in `DEPARTMENT`, plus `StartDate`.

### 2) Mapping of N-ary relationship types (n ≥ 3)
For an n-ary relationship `R` among entity sets `E1..En`:
- Create a new relation `S` containing:
  - Primary keys of all participating entities as **foreign keys**: `PK(E1), ..., PK(En)`.
  - All attributes of relationship `R`.
- The primary key of `S` is usually the combination of all these foreign keys **unless** the problem states a specific cardinality constraint that allows a smaller key (e.g., some functional dependency). In general exams, use the full set of participant keys as PK (or state assumption clearly).

**Example:** `SUPPLY(Supplier, Project, Part, Quantity)` is a ternary relation: table `SUPPLY(SuppID, ProjID, PartID, Quantity)` with PK `(SuppID, ProjID, PartID)` if all participate fully in that combination context.

### 3) Mapping of weak entity types
A **weak entity** `W` depends on an **owner (identifying) entity** `E` through identifying relationship `R`.
- Create relation for `E` with its PK.
- Create relation for `W` with:
  - Its **partial key** (discriminator).
  - **Primary key of owner** `E` as a foreign key.
  - Any attributes of `W`.
- **Primary key of W** = (PK of `E` + partial key of `W`).
- The relationship `R` is usually represented by this foreign key inclusion (no separate table needed if it is a binary identifying relationship with the standard mapping).

**Example:** `DEPENDENT` weak to `EMPLOYEE`: `DEPENDENT(EmpID, DepName, Gender, BDate)`, PK is `(EmpID, DepName)`, `EmpID` is FK to `EMPLOYEE(EmpID)`.

### 4) Mapping of Subset–Superset (Specialization/Generalization)
Common strategies:

**(a) Multiple relations for subclasses (subclass relations only):**
- Relation for superclass: `Super(PK, common_attrs...)`
- For each subclass: `Sub(PK, subclass_attrs...)` where `PK` is also FK referencing `Super(PK)`.
- Good when subclasses have many specific attributes; works for overlapping and disjoint.

**(b) Single relation with type attribute(s):**
- One relation: `Super(PK, common_attrs, type_attr, subclass_specific_attrs nullable...)`
- Use when specialization is disjoint and few subclasses; simple but may have many NULLs.

**(c) Multiple relations including superclass-like merged forms (total specialization):**
- For **total, disjoint** specialization, sometimes create a relation per subclass containing all attributes (common + specific). No separate superclass table is stored separately except logically.
- Use carefully; can cause redundancy if not total.

**Category (Union) mapping:** Create a relation for the category with its own key and a foreign key referencing the superclass table that owns that particular member (implementation often uses a surrogate key and type indicators), or use separate tables with shared surrogate keys. In exams, state: create a category relation with a new key and include foreign keys/indicators to relate to each possible superclass, or describe the chosen approach clearly.

### Conclusion
Correct mapping preserves semantics: keys and foreign keys maintain relationships, weak entities include owner keys in their PK, N-ary relationships become relations with all participant keys, 1:1 can be handled by FK/merge/table choice, and EER hierarchies use subclass tables, single-table, or merged forms depending on constraints.