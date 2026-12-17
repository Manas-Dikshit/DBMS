# Unit 2 — Long Questions (Priority 2)

## Q1) Differentiate between Functional Dependency and Multivalued Dependency. (5–6 marks)

### Introduction
Functional dependencies (FDs) and multivalued dependencies (MVDs) are both integrity constraints used in normalization, but they express different kinds of relationships among attributes. FDs govern the normal forms up to BCNF, while MVDs are needed for 4NF. Understanding the difference explains why a relation can be in BCNF and still contain redundancy.

### Comparison table

| Aspect | Functional Dependency (FD) | Multivalued Dependency (MVD) |
|---|---|---|
| Notation | `X → Y` | `X ↠ Y` |
| Meaning | For each `X` value, exactly one `Y` value (in that tuple set context) | For each `X` value, a set of `Y` values is associated independently of other attributes (in a 4NF sense) |
| Type of constraint | Determines a single value/group functionally | Determines a set-valued dependency (multi-values) |
| Number of determined values | One value of Y per X | Many values of Y per X |
| Normal form | 2NF/3NF/BCNF based on FDs | 4NF based on MVDs |
| Example | `EmpID → EmpName` | `EmpID ↠ Skill` and `EmpID ↠ Project` independently |
| Trivial case | `Y ⊆ X` (always holds) | `Y ⊆ X` or `X ∪ Y = R` gives trivial MVD |
| Independence | Does not model independence between two sets | Explicitly models independence of Y and R−Y for a fixed X |
| Effect of violation | Partial/transitive redundancy, or non-superkey determinant | Repeated combinations of independent facts |
| Remedy | Decompose to 2NF/3NF/BCNF | Decompose to 4NF |

### Explanation with example
An FD such as `EmpID → EmpName` means that once the employee ID is known, the name is uniquely determined. Two rows with the same `EmpID` cannot have different names. This is a one-to-one determination.

An MVD such as `EmpID ↠ Skill` means that an employee can have several skills, and the set of skills does not depend on the set of projects the employee works on. If we store `EmpSkillProject(EID, Skill, Project)` with both `EID ↠ Skill` and `EID ↠ Project`, the table must contain every skill paired with every project, even when a particular skill is unrelated to a particular project. These generated rows are the redundancy that 4NF removes.

### Relationship between FD and MVD
Every FD is also an MVD: if \( X \rightarrow Y \), then \( X \twoheadrightarrow Y \). The reverse is not true. An MVD becomes an FD only when the set of Y values for each X has exactly one member. The complementation rule also distinguishes them: \( X \twoheadrightarrow Y \) implies \( X \twoheadrightarrow R-Y \), whereas an FD has no such rule.

### Key point
MVD indicates that `Y` and other attributes outside `X∪Y` are independent for a fixed `X`, often leading to redundancy if stored together (fixed by 4NF decomposition). A relation may satisfy all FDs and still be in BCNF yet violate 4NF, because BCNF checks only functional dependencies, not multivalued ones.

### Conclusion
FDs determine a single value and drive normalization through BCNF; MVDs determine independent sets of values and drive 4NF. FDs are a special case of MVDs, but MVDs capture redundancy that FDs cannot detect.

**Extra explanation:** An FD is a constraint on all legal instances of a relation, not a statement about one snapshot only. When proving or disproving an FD, use closure and look for a counterexample with two tuples that agree on the left side but differ on the right side. For MVDs, the test is the swap condition: if two tuples agree on X, the tuples obtained by swapping their Y parts must also exist in the relation.

---

## Q2) Explain the difference between 4NF and 5NF. (5–6 marks)

### Introduction
4NF and 5NF are higher normal forms that come after BCNF. They deal with redundancy that functional dependencies alone cannot detect: 4NF handles independent multivalued facts, and 5NF handles join dependencies among three or more relations. Most practical designs stop at 3NF or BCNF, so these forms are mainly of theoretical importance and appear in exams through classic examples.

### 4NF (Fourth Normal Form)
A relation is in **4NF** if it is in **BCNF** and has **no non-trivial multivalued dependencies** `X ↠ Y` where `X` is not a superkey (informally). More carefully: whenever `X ↠ Y` holds and is non-trivial, `X` must be a superkey.

**Fixes:** Redundancy from independent multi-valued facts, e.g., an employee has many skills and many projects stored in one table, causing repeated skill–project combinations.

**Example:** `EmpSkillProject(EmpID, Skill, Project)` with `EmpID ↠ Skill`, `EmpID ↠ Project`, and no relation between Skill–Project except through EmpID. Because `EmpID` is not a superkey of the whole relation, 4NF is violated. Decompose into `EmpSkill(EmpID, Skill)` and `EmpProject(EmpID, Project)`. The original information is recovered by a natural join when both facts are needed together, and no fact is repeated on storage.

### 5NF (Fifth Normal Form / Project-Join Normal Form)
A relation is in **5NF** if it is in **4NF** and **cannot be decomposed into smaller relations by joins without loss** (no non-trivial join dependencies that are not implied by candidate keys). It deals with cases where information can be reconstructed only by joining three or more relations. It is also called Project-Join Normal Form (PJNF).

A join dependency \( \bowtie(R_1, R_2, \ldots, R_n) \) states that \( R = R_1 \bowtie R_2 \bowtie \ldots \bowtie R_n \). 5NF requires that any such dependency be implied by candidate keys; otherwise the relation must be decomposed into those components.

**Example (classic):** `AgentCompanyProduct(Agent, Company, Product)` describing which agents represent which companies for which products. Suppose the valid combinations follow the rule that if an agent represents a company and the company supplies a product and the agent handles that product, then the triple is valid. This relation can be losslessly decomposed into three binary relations `AC(Agent,Company)`, `CP(Company,Product)`, and `AP(Agent,Product)`, but not into just two. If this join dependency is not implied by the keys, the relation is not in 5NF and must be split into the three relations.

### Comparison

| 4NF | 5NF |
|---|---|
| Removes problems from MVDs | Removes problems from certain join dependencies |
| Requires BCNF first | Requires 4NF first |
| Decompose on `X ↠ Y` when `X` not superkey | Decompose when relation is a join of smaller relations not implied by keys |
| Based on two-way independence of attribute sets | Based on reconstruction from three or more projections |
| Common in practice | Rare in typical exams except the classic example |

### Order of application
The normal forms are applied in order: 1NF → 2NF → 3NF → BCNF → 4NF → 5NF. A relation is said to be in the highest normal form it satisfies. Since 5NF implies 4NF, which implies BCNF, a relation in 5NF automatically satisfies all lower forms. A decomposition performed at one level should be checked again at the next level.

### Conclusion
4NF removes redundancy caused by independent multivalued dependencies, while 5NF removes redundancy caused by join dependencies not implied by keys. Both extend normalization beyond functional dependencies, and both require the lower normal forms to hold first.

**Extra explanation:** The practical value of 4NF and 5NF is mostly in design theory. 4NF deals with independent multivalued facts, while 5NF deals with join dependencies among three or more relations. Most routine database designs stop at 3NF or BCNF unless redundancy clearly remains. In exams, identify the dependency type first — MVD for 4NF, join dependency for 5NF — then name the decomposition and verify it is lossless.

---

## Q3) What is Relational Calculus? Explain Tuple Relational Calculus. (5–6 marks)

### Introduction
**Relational calculus** is a **non-procedural** query language: it describes **what** data to retrieve, not **how** to compute it. It is based on predicate logic (first-order logic). A query is written as a formula that the result tuples must satisfy, and the DBMS figures out the execution strategy. This contrasts with relational algebra, which is procedural and specifies the exact order of operations.

Types: **Tuple Relational Calculus (TRC)** and **Domain Relational Calculus (DRC)**. Both are non-procedural and equally expressive; TRC uses variables that range over tuples, while DRC uses variables that range over single attribute values (domains). Relational calculus is the theoretical basis of declarative query languages such as SQL and QBE.

### Tuple Relational Calculus (TRC)
TRC uses **tuple variables** that range over rows of relations. A tuple variable takes on tuples from a relation one at a time.

**General form:**
`{ t | P(t) }`
means "the set of all tuples `t` such that predicate `P(t)` is true."

When only certain attributes are required, we write:
`{ t.A, t.B | P(t) }`
which projects attributes A and B of the qualifying tuples.

**Components:**
- Tuple variable (e.g., `t`, `s`, `e`)
- Membership: `t ∈ R` means tuple variable `t` ranges over relation `R`
- Atomic formulas: `t.A op s.B` or `t.A op c`, where `op ∈ {=, ≠, <, >, ≤, ≥}` and `c` is a constant
- Connectives: `∧` (AND), `∨` (OR), `¬` (NOT), `⇒` (implies)
- Quantifiers: `∃` (there exists), `∀` (for all)
- Free variables appear in the result list; bound variables are introduced by quantifiers.

**Example 1:** Find names of students in the CS department.
`{ t.Name | t ∈ STUDENT ∧ t.Dept = 'CS' }`

**Example 2 (join logic):** Find students enrolled in course ‘DBMS’.
`{ s | s ∈ STUDENT ∧ ∃e (e ∈ ENROLL ∧ e.RollNo = s.RollNo ∧ e.CourseName = 'DBMS') }`

Here `s` is the free variable whose tuples form the result, and `e` is bound by `∃` to link students with their enrolments.

**Example 3 (universal quantifier):** Find students who have enrolled in *all* courses.
`{ s | s ∈ STUDENT ∧ ∀c (c ∈ COURSE ⇒ ∃e (e ∈ ENROLL ∧ e.RollNo = s.RollNo ∧ e.CID = c.CID)) }`

This uses the pattern "for all c, if c is a course then there exists an enrolment" — a standard way to express "all" in TRC.

### Domain Relational Calculus (brief)
DRC uses domain variables ranging over attribute values:
`{ ⟨s, n, d⟩ | ⟨s, n, d, g⟩ ∈ STUDENT ∧ d = 'CS' }`
This returns triples of values (roll number, name, department) for CS students. DRC is equivalent in power to TRC; the choice between them is a matter of notation convenience.

### Safety
A TRC expression should be **safe** (return finite results) by ensuring variables are restricted to domains appearing in the relations or predicates. An unsafe expression such as `{ t | ¬(t ∈ STUDENT) }` would return infinitely many tuples from the universe. Safety is guaranteed when every variable is bound to a relation by a membership condition and does not appear only in a negated subformula without restriction.

### Equivalence and limitations
Relational algebra and relational calculus have equivalent expressive power: any query expressible in one can be expressed in the other (Codd's theorem). Basic TRC cannot express aggregation or recursion without extensions, which is why SQL adds GROUP BY and other features.

### Conclusion
TRC expresses queries declaratively using tuple variables, membership tests, logical connectives, and quantifiers; it is the theoretical basis related to SQL’s declarative nature. DRC is the value-based alternative, and safety ensures finite results.

**Extra explanation:** Tuple relational calculus is non-procedural: it states a condition for result tuples. Membership (`t ∈ R`), logical connectives, and quantifiers are the key notation. Keep every quantified variable connected by a condition, or the expression may become unsafe. A reliable pattern is: free variable for the output relation, `∃` for each related table, and `∀` with `⇒` for "all" queries.

---

## Q4) Explain Semi Join and Left Outer Join with suitable examples. (5–6 marks)

### Introduction
Semi join and left outer join are special join operations used to answer different questions about two relations. A semi join asks only *whether a match exists* and returns rows from the left relation only, while a left outer join returns *all rows from the left relation*, filling in NULLs where no match exists. Both are important in query optimization and distributed databases.

### Semi Join
A **semi join** (`⋉`) returns tuples from the left relation that have at least one matching tuple in the right relation; columns of the right relation are **not** included.

`R ⋉ S = π_{attrs(R)}(R ⋈ S)`

Because the projection removes right-side columns and eliminates duplicates, each qualifying left tuple appears exactly once even if it has several matches in S.

Example: `Student ⋉ Enroll` returns only students who have enrolled in at least one course, with just student attributes and without repeating a student once per enrolment. A student with five enrolments appears once.

**Use:** In distributed databases it reduces network cost, because only the join-attribute values of the right relation need to be shipped before the full result is assembled. The right relation is projected to the join column, sent to the left site, and a semi join filters the left relation locally; only the filtered left rows then participate in the final join.

### Left Outer Join
A **left outer join** (`⟕`) keeps every tuple of the left relation. If no match exists in the right relation, the right-side attributes are filled with `NULL`.

Example: `Student ⟕ Enroll` lists all students, including those with no enrolment; their enrolment columns show `NULL`. This is essential when the left side must be complete — for example, listing every department even if it currently has no employees.

A right outer join (`⟗` in some notations, often `⟖`) is the mirror image: it keeps every tuple of the right relation. A full outer join keeps unmatched tuples from both sides.

### Comparison

| Aspect | Semi Join | Left Outer Join |
|---|---|---|
| Output columns | Only left relation | Left + right relation |
| Unmatched left tuples | Dropped | Kept with `NULL` on right |
| Duplicate left rows | Eliminated | One per matching right row |
| Question answered | "Does a match exist?" | "Show everything from the left, with matches where they exist" |
| Main use | Filtering and reducing data transfer | Preserving all left-side records |
| Expressible as | \( \pi_{R}(R \bowtie S) \) | Join plus union with unmatched left rows padded by NULL |

### Worked illustration
Given `Student(RollNo, Name)` with rows `(1, A)`, `(2, B)`, `(3, C)` and `Enroll(RollNo, CID)` with rows `(1, DBMS)`, `(1, OS)`, `(2, DBMS)`:
- `Student ⋉ Enroll` yields `(1, A)` and `(2, B)` — student 3 has no match and is dropped; student 1 appears once.
- `Student ⟕ Enroll` yields `(1, A, DBMS)`, `(1, A, OS)`, `(2, B, DBMS)`, and `(3, C, NULL)` — every student is retained.

### Conclusion
Semi join answers "does a match exist?" while left outer join answers "show everything from the left, with matches where they exist." Semi join is a filter; left outer join is a preservation operator.

**Extra explanation:** Semi join is useful in distributed databases because it transfers only the joining attribute values, reducing network cost. Left outer join is useful when unmatched rows must still appear; the missing side is padded with `NULL`s. Remember that semi join is *not* the same as a left outer join: semi join removes unmatched left tuples and shows only left columns, whereas left outer join keeps them with NULLs and shows both sides' columns.

---

## Q5) Explain the relational integrity constraints with suitable examples. (5–6 marks)

### Introduction
Integrity constraints are rules that keep data in a relation correct and consistent. They are declared in the schema and enforced by the DBMS for every insert, update, and delete. Declaring constraints in the schema is better than checking them in application code, because all applications then obey the same rules and no program can bypass them. Constraints may be **intrinsic** (inherent in the relational model, such as atomicity of values and uniqueness of keys) or **user-defined** (business rules specific to an organization).

### Constraints

1. **Domain constraint:** Every attribute value must come from its declared domain (type/range). Example: `Age` must be an integer in 0–120, and `Grade` must come from the set {A, B, C, D, F}. This prevents meaningless values such as a negative age.

2. **Key constraint:** No two tuples may have the same primary-key value. Example: `RollNo` uniquely identifies a student, so two students cannot share it. The DBMS automatically creates an index to enforce this and rejects duplicate inserts.

3. **Entity integrity:** A primary key cannot be `NULL`. Example: `Student(RollNo, ...)` requires a non-null `RollNo`, because a NULL would not identify a tuple. This applies to each attribute of a composite primary key.

4. **Referential integrity:** A foreign key must match an existing primary key value or be `NULL` if allowed. Example: `Enroll.RollNo` must refer to an existing `Student.RollNo`. This prevents orphan enrolment rows. The DBMS can reject the violating operation or cascade it (`ON DELETE CASCADE`, `ON UPDATE CASCADE`), or set the referencing value to NULL.

5. **User-defined constraint:** Business rules such as `Salary ≥ 0`, `Grade ∈ {A,B,C,D,F}`, or "a student may enrol in at most six courses." These are declared with `CHECK` clauses or assertions and reflect organization-specific policies.

6. **Not-null and uniqueness constraints:** Required attributes cannot be null (`NOT NULL`), and alternate (candidate) keys must be unique (`UNIQUE`). Example: `Email` may be declared UNIQUE so no two students share an address.

### Enforcement
Constraints may be declared with SQL (`PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`, `UNIQUE`, `DEFAULT`) or implemented through triggers and assertions. The DBMS rejects operations that would violate them and reports an error to the application. Declarative constraints are preferred over triggers because the optimizer can use them and the rules are visible in one place. Constraints can also be declared as deferrable, so they are checked at commit time rather than after each statement — useful for multi-step updates.

### Why constraints matter
Constraints preserve data quality, prevent invalid relationships, and make application logic simpler because the database itself guarantees correctness. They also help the optimizer choose better plans — for example, a UNIQUE constraint can rule out duplicate rows and simplify a join.

### Conclusion
Domain, key, entity, referential, and user-defined constraints together protect correctness; declaring them in the schema is preferable because all applications then obey the same rules. Enforcement happens automatically on every write operation, so the database remains consistent without relying on application code.

**Extra explanation:** Relational constraints protect correctness from accidental or malicious invalid input. Domain constraints restrict types and ranges, keys identify records, entity integrity protects primary keys, and referential integrity protects links among relations. In exam answers, give one concrete example per constraint and state what operation the DBMS would reject if it were violated — that demonstrates both definition and enforcement.
