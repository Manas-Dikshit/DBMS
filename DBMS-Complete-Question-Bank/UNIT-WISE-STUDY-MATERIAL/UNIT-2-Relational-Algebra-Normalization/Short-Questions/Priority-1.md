# Unit 2 — Short Questions (Priority 1)

## 1) What is Functional Dependency?
A **functional dependency** `X → Y` means that in a relation, if two tuples have the same values for attributes in `X`, they must have the same values for attributes in `Y`. Example: `RollNo → Name`.

## 2) What is Multivalued Dependency?
A **multivalued dependency** `X ↠ Y` means that for a fixed value of `X`, the set of `Y` values is independent of the set of values of other attributes in the relation (under the 4NF interpretation). Example: `EmpID ↠ Skill`, `EmpID ↠ Project` independently.

## 3) What is a Candidate Key?
A **candidate key** is a minimal set of attributes that can uniquely identify any tuple in a relation. A relation may have multiple candidate keys; one is chosen as the **primary key**.

## 4) What is Attribute Closure?
The **attribute closure** of a set of attributes `X` (denoted `X^+`) is the set of all attributes that can be functionally determined by `X` using a given set of FDs `F`. It is used to find keys and test FD implications.

## 5) What is Minimal Cover?
A **minimal cover** (minimal set) of FDs is an equivalent set of FDs where: (1) every FD has a single attribute on the RHS, (2) no FD is redundant, and (3) no attribute is extraneous on any LHS. It simplifies dependency analysis for normalization.

## 6) What is Normalization?
**Normalization** is the process of decomposing relations to reduce data redundancy and avoid insertion, deletion, and update anomalies, typically by satisfying normal forms (1NF upward) based on FDs and MVDs.

## 7) What is 2NF, 3NF and BCNF?
- **2NF:** In 1NF and no non-prime attribute is partially dependent on any candidate key.
- **3NF:** In 2NF and no non-prime attribute is transitively dependent on a candidate key (or equivalent LHS/prime rules).
- **BCNF:** For every non-trivial FD `X → A`, `X` is a superkey.

## 8) What is Relational Algebra?
**Relational algebra** is a procedural query language for the relational model. It uses operators (select, project, union, set difference, Cartesian product, rename, join, etc.) to produce new relations from existing ones.

## 9) What is Generalized Projection?
**Generalized projection** extends projection by allowing arithmetic/expressions in the projection list. Example: `π_{RollNo, Marks*0.4 AS Internal}(STUDENT_MARKS)`. It computes new attribute values while projecting.

## 10) What is Tuple Relational Calculus?
**Tuple Relational Calculus (TRC)** is a non-procedural query language where queries are expressed as `{ t | P(t) }` — all tuples `t` satisfying predicate `P`. It uses tuple variables and logic (quantifiers, connectives).