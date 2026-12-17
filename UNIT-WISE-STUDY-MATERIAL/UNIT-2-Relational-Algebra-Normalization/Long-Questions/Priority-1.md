# Unit 2 — Long Questions (Priority 1)

## Q1) What is Functional Dependency? Find the minimal set of FDs / Minimal Cover for a given set of functional dependencies. (5–8 marks)

### Introduction
Functional dependencies (FDs) describe constraints between attributes in a relation. They are fundamental for key discovery and normalization (2NF, 3NF, BCNF). A functional dependency is a property of the *schema* and holds for every legal instance of the relation, not just for one particular snapshot of data. FDs tell us which attributes determine which other attributes, so they let us reason about a design before the database is filled with rows.

### Definition
A **functional dependency** \( X \rightarrow Y \) holds on relation \( R \) if for every valid instance of \( R \), whenever two tuples have the same values for all attributes in \( X \), they must also have the same values for all attributes in \( Y \). Here \( X \) is the determinant and \( Y \) is the dependent.

**Example:** In `STUDENT(RollNo, Name, Dept)`, `RollNo → Name, Dept`. This means two students cannot share a roll number while having different names or departments.

**Types of dependencies:**
- **Trivial FD:** \( X \rightarrow Y \) where \( Y \subseteq X \). It always holds and carries no information, e.g., `RollNo, Name → RollNo`.
- **Non-trivial FD:** \( X \rightarrow Y \) where \( Y \not\subseteq X \), e.g., `RollNo → Name`. These are the dependencies that matter in design.
- **Fully functional dependency:** \( Y \) depends on the whole of a composite key \( X \), not on any part of it.
- **Partial dependency:** \( Y \) depends on only a proper subset of a composite key; this violates 2NF.
- **Transitive dependency:** \( X \rightarrow Y \) and \( Y \rightarrow Z \) imply \( X \rightarrow Z \); this violates 3NF when \( Z \) is non-prime.

### Inference rules (Armstrong’s axioms)
- **Reflexivity:** If \( Y \subseteq X \), then \( X \rightarrow Y \).
- **Augmentation:** If \( X \rightarrow Y \), then \( XZ \rightarrow YZ \).
- **Transitivity:** If \( X \rightarrow Y \) and \( Y \rightarrow Z \), then \( X \rightarrow Z \).

From these three axioms we can derive useful additional rules:
- **Union:** If \( X \rightarrow Y \) and \( X \rightarrow Z \), then \( X \rightarrow YZ \).
- **Decomposition:** If \( X \rightarrow YZ \), then \( X \rightarrow Y \) and \( X \rightarrow Z \).
- **Pseudotransitivity:** If \( X \rightarrow Y \) and \( WY \rightarrow Z \), then \( WX \rightarrow Z \).

Armstrong’s axioms are **sound** (they only derive FDs that really hold) and **complete** (they can derive every FD that follows from a given set). This is why closure-based tests are reliable.

### Attribute closure
The closure of a set of attributes \( X \), written \( X^+ \), is the set of all attributes functionally determined by \( X \) using \( F \). We start with \( X^+ = X \) and repeatedly add attributes whose determinants are contained in \( X^+ \) until nothing new can be added. Closure is used to test whether \( X \) is a superkey (if \( X^+ = R \)), to check whether a given FD is implied by \( F \), and to find extraneous attributes during minimal-cover computation.

### Minimal Cover
A set of FDs \( F_{min} \) is a **minimal cover** (or canonical cover) of \( F \) if it is equivalent to \( F \) (same closure) and satisfies three conditions:
1. Every FD has a **single attribute** on the right-hand side.
2. No FD is **redundant** — removing any FD changes the closure.
3. No attribute on the left-hand side is **extraneous** — removing it changes the closure.

**Algorithm:**
1. **Split RHS:** Replace every \( X \rightarrow Y_1Y_2\ldots Y_n \) with \( X \rightarrow Y_1, X \rightarrow Y_2, \ldots, X \rightarrow Y_n \) using the decomposition rule.
2. **Remove extraneous LHS attributes:** For an FD \( X \rightarrow Y \), test each attribute \( A \in X \) by computing \( (X - \{A\})^+ \) under the current FD set. If \( Y \) is still in that closure, \( A \) is extraneous and can be removed.
3. **Remove redundant FDs:** For each FD \( X \rightarrow Y \), temporarily remove it and compute \( X^+ \) using the remaining FDs. If \( Y \) is still in \( X^+ \), the FD is redundant and can be dropped.

**Worked example:** \( F=\{A\rightarrow BC, B\rightarrow C, A\rightarrow B, AB\rightarrow C\} \).

Step 1 — Split RHS: \( A→B, A→C, B→C, AB→C \).

Step 2 — Check `AB→C`: compute \( A^+ \) using the other FDs. From \( A→B \) we get \( B \), and from \( B→C \) we get \( C \), so \( A^+ = \{A,B,C\} \). Since \( C \in A^+ \), attribute \( B \) is extraneous in `AB→C`; replace `AB→C` by `A→C`. The set now contains `A→B, A→C, B→C, A→C`.

Step 3 — Remove duplicates and check redundancy: `A→C` is redundant because \( A→B \) followed by \( B→C \) already derives \( C \). Dropping it leaves \( \{A→B, B→C\} \).

Final minimal cover: **\( \{A→B, B→C\} \)**.

### Why minimal cover is useful
A minimal cover keeps all the information of the original FD set in a compact form. It is the standard first step for lossless decomposition into 3NF, for finding candidate keys, and for checking whether a decomposition preserves dependencies. A shorter FD set also makes manual exam calculations less error-prone.

### Conclusion
Functional dependencies express which attributes determine others and form the basis of key finding and normalization. A minimal cover is an equivalent, simplified FD set with single-attribute right sides, no redundant FDs, and no extraneous left-side attributes. It is obtained by splitting, removing extraneous attributes, and removing redundant dependencies, with each step justified by attribute closure.

**Extra explanation:** In numerical FD questions, present each step with a short reason. Examiners award marks for the algorithm and verification, not just the final cover. After finding candidate keys, recheck by computing the closure of the proposed key and of every proper subset to confirm minimality. Always state that the closure computed with the reduced set equals the closure of the original set — that is the proof of equivalence.

---

## Q2) Explain normalization. Explain 2NF, 3NF and BCNF with suitable examples. (5–8 marks)

### Introduction
**Normalization** organizes relations to reduce redundancy and avoid insertion, deletion, and modification anomalies. It decomposes large, poorly structured relations into smaller well-structured ones using functional dependencies. The process is stepwise: a relation is tested against a series of normal forms, and if it fails a test, it is decomposed until it satisfies that form. Codd introduced the first three normal forms, and later BCNF, 4NF, and 5NF were added.

### Anomalies that normalization removes
- **Insertion anomaly:** A fact cannot be stored without the presence of unrelated data. Example: a new department with no employees cannot be inserted into `Emp(EID, EName, DeptID, DeptName)` if the key requires an employee.
- **Deletion anomaly:** Deleting a row loses unrelated information. Example: deleting the last employee of a department also loses the department's name.
- **Update (modification) anomaly:** Changing a repeated fact must be done in many rows; missing one creates inconsistency. Example: renaming a department must be repeated for every employee row.

These anomalies arise because the same fact is stored in more than one place, which is exactly what functional dependencies reveal.

### First Normal Form (1NF)
A relation is in 1NF if every attribute value is atomic (single-valued) and there are no repeating groups or nested records. Multivalued or composite attributes are split into separate relations or columns. 1NF is the baseline: every higher normal form assumes the relation is already in 1NF.

### 2NF
A relation is in 2NF if it is in 1NF and no **non-prime** attribute is **partially dependent** on any candidate key. Prime attributes are those that are part of some candidate key. Partial dependency occurs only when the key is composite.

Example: `Enroll(SID,CID,SName,Grade)`, key `(SID,CID)`, with `SID→SName` violates 2NF because `SName` depends on only part of the key (`SID`). The redundant `SName` is repeated for every course a student takes. Decompose into `Student(SID,SName)` and `Enroll(SID,CID,Grade)`. Now `SName` is stored once per student, and both relations are in 2NF.

### 3NF
A relation is in 3NF if it is in 2NF and no non-prime attribute is **transitively dependent** on a candidate key. Equivalent rule: for every non-trivial \( X→A \), X must be a superkey OR A must be prime.

Example: `Emp(EID,EName,DeptID,DeptName)` with `EID→DeptID` and `DeptID→DeptName` violates 3NF because the non-prime attribute `DeptName` is transitively dependent on the key `EID` through `DeptID`. The department name is repeated for each employee. Split into `Emp(EID,EName,DeptID)` and `Dept(DeptID,DeptName)`. The link is preserved by the foreign key `DeptID`, and both relations satisfy 3NF.

### BCNF
A relation is in BCNF if for every non-trivial \( X→A \), **X is a superkey**. BCNF is stricter than 3NF: 3NF allows a non-superkey determinant if the dependent attribute is prime, while BCNF does not allow any non-superkey determinant.

Example: `R(S,C,I)` with FDs `(S,C)→I` and `I→C`, and keys `(S,C)` and `(S,I)`. Here `I→C` violates BCNF because `I` alone is not a superkey (it does not determine `S`). Decompose into `R1(I,C)` — where `I` is the key and the FD becomes legal — and `R2(S,I)`. Both relations are now in BCNF.

### Comparison of normal forms

| Normal form | Condition | Removes |
|---|---|---|
| 1NF | Atomic values, no repeating groups | Nested/multivalued cells |
| 2NF | 1NF + no partial dependency of non-prime attributes | Dependencies on part of a composite key |
| 3NF | 2NF + no transitive dependency of non-prime attributes | Non-prime attributes depending on non-keys |
| BCNF | Every non-trivial determinant is a superkey | All dependency-based redundancy for non-prime and prime dependents |

### Desirable properties of decomposition
A good decomposition should be **lossless-join** (the original relation can be reconstructed exactly by natural joins) and should **preserve dependencies** (all original FDs can be checked on the decomposed relations without joining). Decomposition into 3NF can always achieve both; decomposition into BCNF may force a choice between them in rare cases.

### Conclusion
Normalization progressively removes redundancy: 1NF enforces atomic values, 2NF removes partial dependencies, 3NF removes transitive dependencies of non-prime attributes, and BCNF requires every determinant to be a superkey. Each step is applied only when the corresponding dependency actually exists, and the resulting decomposition should be lossless and dependency-preserving.

**Extra explanation:** To justify each normal form, name the violating dependency: partial dependency for 2NF, transitive dependency for 3NF, and a non-superkey determinant for BCNF. Then decompose and explicitly show that the new relations satisfy the target normal form. In exam answers, list the candidate keys first, mark prime and non-prime attributes, and then test each FD — this makes the reasoning easy to follow and earns step marks.

---

## Q3) What is Multivalued Dependency? Explain 4NF and 5NF with suitable examples. (5–8 marks)

### Multivalued Dependency (MVD)
An MVD \( X \twoheadrightarrow Y \) holds if, for a fixed X value, the set of Y values is independent of the values of other attributes in the relation. Formally, in relation \( R \), \( X \twoheadrightarrow Y \) holds if for every pair of tuples \( t_1, t_2 \) with \( t_1[X] = t_2[X] \), there also exist tuples \( t_3, t_4 \) with the same \( X \) value such that \( t_3[Y] = t_1[Y] \), \( t_4[Y] = t_2[Y] \), and \( t_3[R-Y] = t_2[R-Y] \), \( t_4[R-Y] = t_1[R-Y] \) (the swapped tuples must also exist). MVDs model independent multivalued facts.

**Example:** An employee may have several skills and several projects. If `EmpSkillProject(EID, Skill, Project)` stores both sets together, every skill is paired with every project, producing rows that repeat each fact many times. The dependencies `EID ↠ Skill` and `EID ↠ Project` hold independently.

### Difference from FD
`X→Y` constrains a single determined value set in function of X; `X↠Y` allows a set of independent Y values. An FD says "for this X there is exactly one Y," while an MVD says "for this X there is a set of Y values, and that set does not depend on the remaining attributes." FDs drive 2NF–BCNF; MVDs drive 4NF. Every FD is also a special kind of MVD, but not every MVD is an FD.

### Inference rules for MVDs
MVDs have their own inference rules, analogous to Armstrong's axioms:
- **Complementation:** If \( X \twoheadrightarrow Y \), then \( X \twoheadrightarrow R - Y \). (This is unique to MVDs and has no FD counterpart.)
- **Augmentation:** If \( X \twoheadrightarrow Y \) and \( V \subseteq W \), then \( XW \twoheadrightarrow YV - W \).
- **Transitivity:** If \( X \twoheadrightarrow Y \) and \( Y \twoheadrightarrow Z \), then \( X \twoheadrightarrow Z - Y \).
- **Replication:** If \( X \rightarrow Y \), then \( X \twoheadrightarrow Y \).
- **Coalescence:** If \( X \twoheadrightarrow Y \) and \( Z \rightarrow Y \) with \( Z \cap Y = \varnothing \), then \( X \rightarrow Y \).

An MVD is **trivial** if \( Y \subseteq X \) or \( X \cup Y = R \); trivial MVDs hold in every relation and impose no constraint.

### 4NF
A relation is in 4NF if it is in BCNF and has no non-trivial MVD \( X \twoheadrightarrow Y \) where X is not a superkey. More precisely, whenever a non-trivial \( X \twoheadrightarrow Y \) holds, X must be a superkey.

Example: `EmpSkillProject(EID,Skill,Project)` with `EID ↠ Skill` and `EID ↠ Project` independently causes repeated skill–project pairs. Since `EID` is not a superkey of the full relation, 4NF is violated. Decompose losslessly into `EmpSkill(EID,Skill)` and `EmpProject(EID,Project)`. Each table stores one kind of fact, and the cross-product is reconstructed by a join only when needed.

### 5NF (PJNF)
A relation is in 5NF if it is in 4NF and has no non-trivial join dependency not implied by candidate keys. A join dependency \( \bowtie(R_1, R_2, \ldots, R_n) \) says that the relation equals the join of its projections. 5NF is also called Project-Join Normal Form (PJNF). It avoids redundancy that appears only when three or more relations are joined; a relation that cannot be losslessly decomposed into smaller relations is already in 5NF.

Classic example: a ternary supplier–part–project relation where a particular part is supplied by a supplier only for a specific project combination. Such a relation may be losslessly decomposed into the binary relations `SP(Supplier,Part)`, `PJ(Part,Project)`, and `SP(Supplier,Project)`, but not into just two of them. If such a join dependency exists and is not implied by the keys, 5NF requires the three-way decomposition.

### Comparison

| Aspect | 4NF | 5NF |
|---|---|---|
| Based on | Multivalued dependencies | Join dependencies |
| Requires | BCNF first | 4NF first |
| Fixes | Independent multivalued facts | Redundancy revealed only by joining 3+ relations |
| Typical action | Split on \( X \twoheadrightarrow Y \) when X is not a superkey | Decompose into the component relations of the join dependency |
| Frequency in practice | Occasionally needed | Very rare |

### Conclusion
4NF removes redundancy caused by independent multivalued facts; 5NF removes special join-dependency redundancy that survives 4NF. Both are higher normal forms applied only after 3NF/BCNF and only when the corresponding dependency actually exists.

**Extra explanation:** A useful MVD example is an employee with many skills and many projects. Storing every skill–project pair repeats both facts unnecessarily. Splitting into `EmpSkill` and `EmpProject` preserves exactly the same information with less redundancy. Remember that the complementation rule is the fastest way to spot a hidden MVD: if `EID ↠ Skill` holds, then `EID ↠ Project` also holds in a three-attribute relation.

---

## Q4) Explain Relational Algebra operators with suitable examples: Selection, Projection, Join, Rename, Generalized Projection. (5–8 marks)

### Relational Algebra
Relational algebra is a **procedural** query language in which operators take relations as input and return relations as output (closure property). Because the output of every operator is itself a relation, operators can be chained into complex expressions. It is the theoretical foundation of SQL execution: a SQL query is translated into a relational algebra expression (a query tree), which the optimizer then rewrites into an efficient plan.

Relational algebra operators are grouped into:
- **Unary operators:** selection, projection, rename, generalized projection.
- **Binary operators:** join and the set operations (union, intersection, set difference, Cartesian product).
- **Additional operators:** division and outer joins.

### 1. Selection (σ)
Selection filters tuples that satisfy a predicate (selection condition). It operates on rows and produces a horizontal subset of the relation.

\( \sigma_{Salary>50000}(EMP) \)

We can combine conditions with AND (\( \land \)), OR (\( \lor \)), and NOT (\( \neg \)), e.g., \( \sigma_{Dept='CSE' \land Salary>50000}(EMP) \). Selection **does not change the attributes (degree)** of the relation; it only reduces the number of tuples. It is commutative and can be pushed down below joins, which is a key optimization rule.

### 2. Projection (π)
Projection selects required attributes and removes duplicate tuples. It operates on columns and produces a vertical subset of the relation.

\( \pi_{Name,Dept}(EMP) \)

The result contains only the listed columns, and if two rows become identical after projection, only one copy is kept. Projection **reduces the degree** of the relation. It should be pushed down wherever possible to reduce the amount of data carried through later operations.

### 3. Join (⋈)
Join combines related tuples from two relations. It is the most important operator for querying normalized tables, where information is spread across several relations.

- **Theta join:** uses an arbitrary condition, e.g., \( EMP \bowtie_{EMP.Salary > DEPT.Budget} DEPT \).
- **Equi join:** theta join where the condition is equality, e.g., \( EMP \bowtie_{EMP.DeptID=DEPT.DeptID} DEPT \).
- **Natural join:** automatically joins on all common attributes and removes duplicate columns, written \( EMP \bowtie DEPT \) when both share `DeptID`.
- **Outer joins:** keep unmatched tuples by padding with NULLs (left, right, full).

A join is equivalent to a Cartesian product followed by a selection, and it is associative and commutative — properties heavily used by query optimizers to reorder joins.

### 4. Rename (ρ)
Rename changes the name of a relation or its attributes, or assigns a name to an intermediate result.

\( \rho_{E(ID,Name)}(EMP) \)

This makes the expression clearer, allows a relation to be joined with itself, and lets us refer to attributes by convenient names. Rename does not change the tuples or the number of attributes — only the names.

### 5. Generalized projection
Generalized projection extends ordinary projection by allowing arithmetic expressions, functions, or computed values in the projection list.

\( \pi_{EID, Salary*12 \rightarrow AnnualSalary}(EMP) \)

Instead of only copying existing columns, it computes new ones (annual salary, total marks, formatted names). This makes relational algebra expressive enough to model SQL expressions such as `SELECT Salary*12 AS AnnualSalary ...`.

### 6. Set operations (brief)
Union \( \cup \), intersection \( \cap \), set difference \( - \), and Cartesian product \( \times \) combine relations that meet union compatibility (same degree and compatible domains). Cartesian product pairs every tuple of one relation with every tuple of the other and forms the basis of joins.

### Conclusion
Selection reduces tuples, projection reduces attributes, join connects relations, rename provides clarity, and generalized projection computes derived values. Together they form a complete, composable set of operations for expressing relational queries.

**Extra explanation:** When writing relational algebra, mention the degree and cardinality effect of each operator. Selection reduces cardinality but not degree; projection reduces degree (and may reduce cardinality by removing duplicates); join usually increases degree and may increase cardinality; rename affects neither. This helps verify an expression even before evaluating data. Remember that every operator returns a relation — the closure property — so expressions can be nested freely.

---

## Q5) Convert SQL queries into equivalent Relational Algebra and Tuple Relational Calculus statements. (5–8 marks)

### Introduction
SQL is declarative; relational algebra is procedural; tuple relational calculus (TRC) is logic-based. Conversion is systematic because each SQL clause maps to one construct:
- `SELECT` → projection \( \pi \)
- `WHERE` → selection \( \sigma \)
- `FROM`/`JOIN` → join \( \bowtie \)
- `GROUP BY` / aggregates → grouping and aggregate operators (e.g., \( \mathcal{G} \))
- TRC: \( \{t \mid P(t)\} \), using `∃` (exists) and `∀` (for all) for joined relations.

Domain relational calculus (DRC) is the other form of relational calculus; it uses domain variables ranging over attribute values rather than tuple variables. TRC and DRC are equally expressive and are both non-procedural.

### Example 1 — Simple selection and projection
SQL: `SELECT Name FROM Student WHERE Dept='CSE';`

RA: \( \pi_{Name}(\sigma_{Dept='CSE'}(Student)) \)

TRC: \( \{t.Name \mid t \in Student \land t.Dept='CSE'\} \)

DRC: \( \{\langle n \rangle \mid \exists s,d,g\,(\langle s,n,d,g\rangle \in Student \land d='CSE')\} \)

Here the `WHERE` clause becomes a selection, and the `SELECT` list becomes a projection. In TRC the tuple variable `t` is constrained to `Student` and then filtered by the predicate.

### Example 2 — Multi-table join
SQL: `SELECT S.Name, C.Title FROM Student S JOIN Enroll E ON S.RollNo=E.RollNo JOIN Course C ON E.CID=C.CID;`

RA: \( \pi_{S.Name,C.Title}(Student \bowtie Enroll \bowtie Course) \)

TRC: \( \{\langle s.Name,c.Title\rangle \mid s\in Student \land \exists e\in Enroll\,\exists c\in Course\,(e.RollNo=s.RollNo \land c.CID=e.CID)\} \)

Each joined table is represented by an existential quantifier in TRC, and the join conditions become equality predicates linking the variables. Only the requested attributes appear in the result tuple.

### Example 3 — Selection with OR and a non-equality condition
SQL: `SELECT RollNo FROM Student WHERE Dept='CSE' OR Marks>90;`

RA: \( \pi_{RollNo}(\sigma_{Dept='CSE' \lor Marks>90}(Student)) \)

TRC: \( \{t.RollNo \mid t \in Student \land (t.Dept='CSE' \lor t.Marks>90)\} \)

Logical connectives in SQL map directly to \( \land \), \( \lor \), and \( \neg \) in both algebra predicates and calculus formulas.

### Example 4 — Aggregation with grouping
SQL: `SELECT Dept, COUNT(*) FROM Student GROUP BY Dept;`

RA: \( \mathcal{G}_{Dept,\,COUNT(*)}(Student) \) (grouping operator, sometimes written \( {}_{Dept}\mathcal{G}_{COUNT(*)}(Student) \))

TRC: pure TRC has no aggregation, so this query is expressed with extended calculus or relational algebra with the grouping operator. This is a known limitation: basic relational algebra and calculus are not relationally complete for aggregate queries, and SQL extends them.

### Steps for systematic conversion
1. Identify the tables in the `FROM` clause and join them first (natural or theta join).
2. Apply the `WHERE` condition as a selection on the joined result.
3. Apply `GROUP BY` and aggregates if present.
4. Finally apply projection for the `SELECT` list (projection last, because earlier projection can remove attributes needed by conditions).
5. For TRC, write one tuple variable per table and use `∃` for every table except the one whose attributes appear in the output.
6. Ensure the expression is **safe** — every variable is restricted to a relation so the result is finite.

### Conclusion
Conversion becomes systematic when each SQL clause is mapped to one algebra or logic construct, and each joined relation is represented by an existential variable in TRC. The natural order is join → select → group → project, and the reverse order is used conceptually for TRC where formulas describe the desired result rather than the steps.

**Extra explanation:** SQL is declarative while relational algebra is procedural — algebra gives an explicit order of operations, whereas SQL only states the desired result. For conversion, translate `WHERE` into selection, `SELECT` into projection, and joins into `⋈` conditions. For tuple calculus, use an existential quantifier for each joined table and keep only the requested attributes in the result tuple. Always apply projection last in algebra, since projecting early can discard columns still needed by the `WHERE` clause.
