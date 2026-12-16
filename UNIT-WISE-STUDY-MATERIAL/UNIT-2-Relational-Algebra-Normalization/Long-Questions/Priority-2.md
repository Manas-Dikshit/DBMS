# Unit 2 — Long Questions (Priority 2)

## Q1) Differentiate between Functional Dependency and Multivalued Dependency. (5–6 marks)

| Aspect | Functional Dependency (FD) | Multivalued Dependency (MVD) |
|---|---|---|
| Notation | `X → Y` | `X ↠ Y` |
| Meaning | For each `X` value, exactly one `Y` value (in that tuple set context) | For each `X` value, a set of `Y` values is associated independently of other attributes (in a 4NF sense) |
| Type of constraint | Determines a single value/group functionally | Determines a set-valued dependency (multi-values) |
| Normal form | 2NF/3NF/BCNF based on FDs | 4NF based on MVDs |
| Example | `EmpID → EmpName` | `EmpID ↠ Skill` and `EmpID ↠ Project` independently |
| Trivial case | `Y ⊆ X` or `X → all attributes in effect` contextually trivial forms | `Y ⊆ X` or `X ∪ Y = R` gives trivial MVD |

**Key point:** MVD indicates that `Y` and other attributes outside `X∪Y` are independent for a fixed `X`, often leading to redundancy if stored together (fixed by 4NF decomposition).

---


**Extra explanation:** An FD is a constraint on all legal instances of a relation, not a statement about one snapshot only. When proving or disproving an FD, use closure and look for a counterexample with two tuples that agree on the left side but differ on the right side.

## Q2) Explain the difference between 4NF and 5NF. (5–6 marks)

### 4NF (Fourth Normal Form)
A relation is in **4NF** if it is in **BCNF** and has **no non-trivial multivalued dependencies** `X ↠ Y` where `X` is not a superkey (informally). More carefully: whenever `X ↠ Y` holds and is non-trivial, `X` must be a superkey.

**Fixes:** Redundancy from independent multi-valued facts (e.g., an employee has many skills and many projects stored in one table causing repeated combinations).

**Example:** `EmpSkillProject(EmpID, Skill, Project)` with `EmpID ↠ Skill`, `EmpID ↠ Project` and no relation between Skill–Project except through EmpID → decompose into `EmpSkill(EmpID, Skill)` and `EmpProject(EmpID, Project)`.

### 5NF (Fifth Normal Form / Project-Join Normal Form)
A relation is in **5NF** if it is in **4NF** and **cannot be decomposed into smaller relations by joins without loss** (no non-trivial join dependencies that are not implied by candidate keys). It deals with cases where information can be reconstructed only by joining three or more relations (join dependency).

**Example (classic):** `AgentCompanyProduct` relation that is losslessly joinable into three binary relations but not into two — 5NF requires decomposing to those three if a join dependency exists not implied by keys.

### Comparison
| 4NF | 5NF |
|---|---|
| Removes problems from MVDs | Removes problems from certain join dependencies |
| Requires BCNF first | Requires 4NF first |
| Decompose on `X ↠ Y` when `X` not superkey | Decompose when relation is a join of smaller relations not implied by keys |
| Common in practice | Rare in typical exams except the classic example |

---


**Extra explanation:** The practical value of 4NF and 5NF is mostly in design theory. 4NF deals with independent multivalued facts, while 5NF deals with join dependencies among three or more relations. Most routine database designs stop at 3NF or BCNF unless redundancy clearly remains.

## Q3) What is Relational Calculus? Explain Tuple Relational Calculus. (5–6 marks)

### Relational Calculus
**Relational calculus** is a **non-procedural** query language: it describes **what** data to retrieve, not **how** to compute it. It is based on predicate logic.

Types: **Tuple Relational Calculus (TRC)** and **Domain Relational Calculus (DRC)**.

### Tuple Relational Calculus (TRC)
TRC uses **tuple variables** that range over rows of relations.

**General form:**
`{ t | P(t) }`
means “the set of all tuples `t` such that predicate `P(t)` is true.”

**Components:**
- Tuple variable (e.g., `t`)
- Atomic formulas: `t ∈ R`, `t.A op s.B` (or constants), where `op ∈ {=, ≠, <, >, ≤, ≥}`
- Connectives: `∧` (AND), `∨` (OR), `¬` (NOT)
- Quantifiers: `∃` (there exists), `∀` (for all)

**Example:** Find names of students in CS department.
`{ t.Name | t ∈ STUDENT ∧ t.Dept = 'CS' }`

**Example with join logic:** Students who enrolled in course ‘DBMS’.
`{ s | s ∈ STUDENT ∧ ∃e (e ∈ ENROLL ∧ e.RollNo = s.RollNo ∧ e.CourseName = 'DBMS') }`

### Safety (brief)
A TRC expression should be **safe** (return finite results) by ensuring variables are restricted to domains appearing in the relations/predicates.

### Conclusion
TRC expresses queries declaratively using tuple variables and logic formulas; it is the theoretical basis related to SQL’s declarative nature.


**Extra explanation:** Tuple relational calculus is non-procedural: it states a condition for result tuples. Membership (`t ∈ R`), logical connectives, and quantifiers are the key notation. Keep every quantified variable connected by a condition, or the expression may become unsafe.

---

## Q4) Explain Semi Join and Left Outer Join with suitable examples. (5–6 marks)

### Semi Join
A **semi join** (`⋉`) returns tuples from the left relation that have at least one matching tuple in the right relation; columns of the right relation are **not** included.

`R ⋉ S = π_{attrs(R)}(R ⋈ S)`

Example: `Student ⋉ Enroll` returns only students who have enrolled in at least one course, without repeating a student once per enrolment.

**Use:** In distributed databases it reduces network cost, because only the join-attribute values of the right relation need to be shipped before the full result is assembled.

### Left Outer Join
A **left outer join** (`⟕`) keeps every tuple of the left relation. If no match exists in the right relation, the right-side attributes are filled with `NULL`.

Example: `Student ⟕ Enroll` lists all students, including those with no enrolment; their enrolment columns show `NULL`.

### Comparison
| Aspect | Semi Join | Left Outer Join |
|---|---|---|
| Output columns | Only left relation | Left + right relation |
| Unmatched left tuples | Dropped | Kept with `NULL` on right |
| Duplicate left rows | Eliminated | One per matching right row |

### Conclusion
Semi join answers “does a match exist?” while left outer join answers “show everything from the left, with matches where they exist.”

**Extra explanation:** Semi join is useful in distributed databases because it transfers only the joining attribute values, reducing network cost. Left outer join is useful when unmatched rows must still appear; the missing side is padded with `NULL`s.

---

## Q5) Explain the relational integrity constraints with suitable examples. (5–6 marks)

### Introduction
Integrity constraints are rules that keep data in a relation correct and consistent. They are declared in the schema and enforced by the DBMS for every insert, update, and delete.

### Constraints
1. **Domain constraint:** Every attribute value must come from its declared domain (type/range). Example: `Age` must be an integer in 0–120.
2. **Key constraint:** No two tuples may have the same primary-key value. Example: `RollNo` uniquely identifies a student.
3. **Entity integrity:** A primary key cannot be `NULL`. Example: `Student(RollNo, ...)` requires a non-null `RollNo`.
4. **Referential integrity:** A foreign key must match an existing primary key or be `NULL` if allowed. Example: `Enroll.RollNo` must refer to an existing `Student.RollNo`.
5. **User-defined constraint:** Business rules such as `Salary ≥ 0` or `Grade ∈ {A,B,C,D,F}`.
6. **Not-null and uniqueness constraints:** Required attributes cannot be null; alternate keys must be unique.

### Enforcement
Constraints may be declared with SQL (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`, `UNIQUE`, `DEFAULT`) or implemented through triggers. The DBMS rejects operations that would violate them, and can optionally cascade updates/deletes through foreign keys.

### Conclusion
Domain, key, entity, referential, and user-defined constraints together protect correctness; declaring them in the schema is preferable because all applications then obey the same rules.

**Extra explanation:** Relational constraints protect correctness from accidental or malicious invalid input. Domain constraints restrict types and ranges, keys identify records, entity integrity protects primary keys, and referential integrity protects links among relations.

