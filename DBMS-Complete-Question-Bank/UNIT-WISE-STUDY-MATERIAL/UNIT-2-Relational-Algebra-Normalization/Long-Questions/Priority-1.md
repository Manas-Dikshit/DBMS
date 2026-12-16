# Unit 2 — Long Questions (Priority 1)

## Q1) What is Functional Dependency? Find the minimal set of FDs / Minimal Cover for a given set of functional dependencies. (5–8 marks)

### Introduction
Functional dependencies (FDs) describe constraints between attributes in a relation. They are fundamental for key discovery and normalization (2NF, 3NF, BCNF).

### Definition
A **functional dependency** \( X \rightarrow Y \) holds on relation \( R \) if for every valid instance of \( R \), whenever two tuples have the same values for all attributes in \( X \), they must also have the same values for all attributes in \( Y \). Here \( X \) is the determinant and \( Y \) is the dependent.

**Example:** In `STUDENT(RollNo, Name, Dept)`, `RollNo → Name, Dept`.

### Inference rules (Armstrong’s axioms)
- **Reflexivity:** If \( Y \subseteq X \), then \( X \rightarrow Y \).
- **Augmentation:** If \( X \rightarrow Y \), then \( XZ \rightarrow YZ \).
- **Transitivity:** If \( X \rightarrow Y \) and \( Y \rightarrow Z \), then \( X \rightarrow Z \).

### Minimal Cover
A set of FDs \( F_{min} \) is a **minimal cover** if (1) every FD has a single attribute on the RHS, (2) no FD is redundant, and (3) no LHS attribute is extraneous.

**Algorithm:** split RHS → remove extraneous LHS attributes by closure tests → remove redundant FDs.

**Worked example:** \( F=\{A\rightarrow BC, B\rightarrow C, A\rightarrow B, AB\rightarrow C\} \).  
Split RHS: \( A→B, A→C, B→C, AB→C \). In `AB→C`, using `A→B,A→C,B→C`, \( A^+ = \{A,B,C\} \), so B is extraneous; replace by `A→C`. Now `A→C` is redundant because \( A→B, B→C \) derive C. Final minimal cover: **\( \{A→B, B→C\} \)**.

### Conclusion
Minimal cover is the simplified equivalent set of FDs used for key finding and normalization. Present each step with closure justification in exams.

**Extra explanation:** In numerical FD questions, present each step with a short reason. Examiners award marks for algorithm and verification, not just the final cover. After finding candidate keys, recheck by computing closure of the proposed key and of every proper subset.

---

## Q2) Explain normalization. Explain 2NF, 3NF and BCNF with suitable examples. (5–8 marks)

### Introduction
**Normalization** organizes relations to reduce redundancy and avoid insertion, deletion, and modification anomalies. It decomposes relations using functional dependencies.

### 2NF
A relation is in 2NF if it is in 1NF and no **non-prime** attribute is **partially dependent** on any candidate key.  
Example: `Enroll(SID,CID,SName,Grade)`, key `(SID,CID)`, with `SID→SName` violates 2NF. Decompose into `Student(SID,SName)` and `Enroll(SID,CID,Grade)`.

### 3NF
A relation is in 3NF if it is in 2NF and no non-prime attribute is **transitively dependent** on a candidate key. Equivalent rule: for every non-trivial \( X→A \), X must be superkey OR A must be prime.  
Example: `Emp(EID,EName,DeptID,DeptName)` with `EID→DeptID, DeptID→DeptName` violates 3NF; split into `Emp(EID,EName,DeptID)` and `Dept(DeptID,DeptName)`.

### BCNF
A relation is in BCNF if for every non-trivial \( X→A \), **X is a superkey**.  
Example: `R(S,C,I)` with FDs `(S,C)→I` and `I→C`, and keys `(S,C)` and `(S,I)`. `I→C` violates BCNF because I is not a superkey. Decompose into `R1(I,C)` and `R2(S,I)`.

### Conclusion
2NF removes partial dependency, 3NF removes transitive dependency of non-prime attributes, and BCNF requires every determinant to be a superkey.

**Extra explanation:** To justify each normal form, name the violating dependency: partial dependency for 2NF, transitive dependency for 3NF, and a non-superkey determinant for BCNF. Then decompose and show that the new relations satisfy the target normal form.

---

## Q3) What is Multivalued Dependency? Explain 4NF and 5NF with suitable examples. (5–8 marks)

### Multivalued Dependency (MVD)
An MVD \( X \twoheadrightarrow Y \) holds if, for a fixed X value, the set of Y values is independent of the values of other attributes in the relation. MVDs model independent multivalued facts.

**Difference from FD:** `X→Y` constrains a single determined value set in function of X; `X↠Y` allows a set of independent Y values. FDs drive 2NF–BCNF; MVDs drive 4NF.

### 4NF
A relation is in 4NF if it is in BCNF and has no non-trivial MVD \( X \twoheadrightarrow Y \) where X is not a superkey.  
Example: `EmpSkillProject(EID,Skill,Project)` with `EID ↠ Skill` and `EID ↠ Project` independently causes repeated pairs. Decompose into `EmpSkill(EID,Skill)` and `EmpProject(EID,Project)`.

### 5NF (PJNF)
A relation is in 5NF if it is in 4NF and has no non-trivial join dependency not implied by candidate keys. It avoids redundancy that appears only when three or more relations are joined. Classic example: a ternary supplier–part–project relation that decomposes into binary relations without loss.

### Conclusion
4NF removes redundancy caused by independent multivalued facts; 5NF removes special join-dependency redundancy.

**Extra explanation:** A useful MVD example is an employee with many skills and many projects. Storing every skill-project pair repeats both facts unnecessarily. Splitting into `EmpSkill` and `EmpProject` preserves exactly the same information with less redundancy.

---

## Q4) Explain Relational Algebra operators with suitable examples: Selection, Projection, Join, Rename, Generalized Projection. (5–8 marks)

### Relational Algebra
Relational algebra is a **procedural** query language in which operators take relations as input and return relations as output (closure property).

1. **Selection (σ):** Filters tuples satisfying a predicate. \( \sigma_{Salary>50000}(EMP) \).
2. **Projection (π):** Selects required attributes and removes duplicates. \( \pi_{Name,Dept}(EMP) \).
3. **Join (⋈):** Combines related tuples from two relations. Theta join uses an arbitrary condition; equi join uses equality; natural join uses all common attributes. \( EMP \bowtie_{EMP.DeptID=DEPT.DeptID} DEPT \).
4. **Rename (ρ):** Renames a relation or attributes. \( \rho_{E(ID,Name)}(EMP) \).
5. **Generalized projection:** Allows expressions in the projection list. \( \pi_{EID, Salary*12 \rightarrow AnnualSalary}(EMP) \).

### Conclusion
Selection reduces tuples, projection reduces attributes, join connects relations, rename provides clarity, and generalized projection computes derived values.

**Extra explanation:** When writing relational algebra, mention the degree of the result. Selection does not change attributes, projection reduces attributes, join combines attributes, and rename changes names. This helps verify an expression even before evaluating data.

---

## Q5) Convert SQL queries into equivalent Relational Algebra and Tuple Relational Calculus statements. (5–8 marks)

### Introduction
SQL is declarative; relational algebra is procedural; tuple relational calculus (TRC) is logic-based. Conversion rules:
- `SELECT` → projection \( \pi \)
- `WHERE` → selection \( \sigma \)
- `FROM`/`JOIN` → join \( \bowtie \)
- TRC: \( \{t \mid P(t)\} \), using `∃` for joined relations.

### Example 1
SQL: `SELECT Name FROM Student WHERE Dept='CSE';`  
RA: \( \pi_{Name}(\sigma_{Dept='CSE'}(Student)) \)  
TRC: \( \{t.Name \mid t \in Student \land t.Dept='CSE'\} \)

### Example 2
SQL: `SELECT S.Name, C.Title FROM Student S JOIN Enroll E ON S.RollNo=E.RollNo JOIN Course C ON E.CID=C.CID;`  
RA: \( \pi_{S.Name,C.Title}(Student \bowtie Enroll \bowtie Course) \)  
TRC: \( \{\langle s.Name,c.Title\rangle \mid s\in Student \land \exists e\in Enroll\,\exists c\in Course\,(e.RollNo=s.RollNo \land c.CID=e.CID)\} \)

### Conclusion
Conversion becomes systematic when each SQL clause is mapped to one algebra or logic construct, and each joined relation is represented by an existential variable in TRC.

**Extra explanation:** SQL is declarative while relational algebra is procedural. For conversion, translate `WHERE` into selection, `SELECT` into projection, and joins into `⋈` conditions. For tuple calculus, use an existential quantifier for each joined table and keep only the requested attributes in the result tuple.
