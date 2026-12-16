# Unit 2 — Long Questions (Priority 1)

## Q1) What is Functional Dependency? Find the minimal set of FDs / Minimal Cover for a given set of functional dependencies. (5–8 marks)

### Introduction
Functional dependencies (FDs) describe constraints between attributes in a relation. They are fundamental for key discovery and normalization (2NF, 3NF, BCNF).

### Definition
A **functional dependency** `X → Y` holds on relation `R` if for every valid instance of `R`, whenever two tuples have the same values for all attributes in `X`, they must also have the same values for all attributes in `Y`. Here `X` is the **determinant** and `Y` is the **dependent**.

**Example:** In `STUDENT(RollNo, Name, Dept)`, `RollNo → Name, Dept` usually holds.

### Inference rules (Armstrong’s axioms, summary)
- **Reflexivity:** If `Y ⊆ X`, then `X → Y`.
- **Augmentation:** If `X → Y`, then `XZ → YZ`.
- **Transitivity:** If `X → Y` and `Y → Z`, then `X → Z`.
(Union, decomposition, pseudotransitivity follow from these.)

### Minimal Cover (Minimal Set of FDs)
A set of FDs `F_min` is a **minimal cover** of `F` if:
1. Every FD in `F_min` has a **single attribute** on the right side.
2. No FD can be removed from `F_min` without changing the closure (no redundant FDs).
3. No attribute can be removed from the **left side** of any FD in `F_min` (no extraneous LHS attributes).

### Algorithm (standard steps)
1. **Right side reduction:** Replace each `X → Y1Y2...` with `X → Y1, X → Y2, ...`
2. **Left side reduction (remove extraneous attributes):** For each FD `X → A`, for each `B ∈ X`, check if `A ∈ (X − {B})^+` under remaining FDs; if yes, remove `B` from LHS.
3. **Remove redundant FDs:** For each FD `f` in turn, check if `f` is implied by `F − {f}` (i.e. right side attribute derivable from LHS of `f` using others); if yes, delete `f`.

### Worked example
Let `F = {A → BC, B → C, A → B, AB → C}`. Find minimal cover.

**Step 1 (RHS to single attributes):** `A → B, A → C, B → C, A → B, AB → C` → after removing duplicate `A → B`, we get `{A → B, A → C, B → C, AB → C}`.

**Step 2 (LHS reduction):** Check `AB → C`.
Compute closure of `A` under `{A → B, A → C, B → C}`: `A^+ = {A,B,C}` so `C` is derivable from `A` alone. Thus `B` is extraneous in `AB → C`. Replace by `A → C`.
Now set is `{A → B, A → C, B → C, A → C}` → remove duplicate `A → C`: `{A → B, A → C, B → C}`.

**Step 3 (remove redundant FDs):** Check `A → C`: can we derive `C` from `{A → B, B → C}`? `A^+ (without A→C) = {A,B,C}` gives `C` — yes, redundant. Remove it. Remaining `{A → B, B → C}`.
Check others: `A → B` not derivable without it? `A^+ = {A}` under `{B→C}` no. `B → C` no. So minimal cover is **`{A → B, B → C}`**.

### Conclusion
Minimal cover simplifies FDs while preserving the same closure, making key finding and normalization easier. Always apply RHS split, LHS reduction, then redundancy removal in order.

---

## Q2) Explain normalization. Explain 2NF, 3NF and BCNF with suitable examples. (5–8 marks)

### Introduction
**Normalization** is the process of organizing relations to reduce redundancy and avoid update anomalies (insertion, deletion, modification). It uses FDs (and sometimes MVDs) to decompose relations into better structures.

### Normal forms (overview)
- **1NF:** Atomic (indivisible) attribute values; no repeating groups.
- Higher forms remove specific anomalies based on keys and dependencies.

### 2NF (Second Normal Form)
A relation is in **2NF** if it is in **1NF** and **no non-prime attribute is partially dependent** on any candidate key.  
- **Partial dependency:** A non-prime attribute depends on a proper subset of a composite candidate key.  
- If the candidate key is a single attribute, 1NF relations with non-prime attributes are typically in 2NF (check carefully).

**Example (violation):** `Enroll(StudentID, CourseID, StudentName, Grade)` with candidate key `(StudentID, CourseID)`. `StudentName → StudentID?` No, better: `StudentID → StudentName` means `StudentName` depends only on part of the key → partial dependency.  
**Fix:** Decompose into `Student(StudentID, StudentName)` and `Enroll(StudentID, CourseID, Grade)`.

### 3NF (Third Normal Form)
A relation is in **3NF** if it is in **2NF** and **no non-prime attribute is transitively dependent** on any candidate key.  
Equivalently (standard): for every FD `X → A` with `A` non-prime, `X` must be a **superkey**, OR `A` must be a **prime attribute** (part of some candidate key).

**Example (violation):** `Emp(EmpID, EmpName, DeptID, DeptName)` with `EmpID → DeptID`, `DeptID → DeptName` (transitive). `DeptName` depends on `DeptID`, not directly on key.  
**Fix:** `Emp(EmpID, EmpName, DeptID)` and `Dept(DeptID, DeptName)`.

### BCNF (Boyce–Codd Normal Form)
A relation is in **BCNF** if for every non-trivial FD `X → A`, `X` is a **superkey**. (Stricter than 3NF in some cases.)

**Example (violation of BCNF but sometimes 3NF):** `CourseTeach(Student, Course, Instructor)` with FDs `{(Student, Course) → Instructor, Instructor → Course}`. Candidate keys can be `(Student, Course)` and `(Student, Instructor)`. The FD `Instructor → Course`: `Instructor` is not a superkey → violates BCNF.  
**Fix:** Decompose into `Teach1(Instructor, Course)` and `Teach2(Student, Instructor)`.

### Comparison (short)
- 2NF removes partial dependency on composite keys.
- 3NF removes transitive dependency of non-prime attributes.
- BCNF removes all non-trivial FDs where LHS is not a superkey (may split relations further; sometimes loses dependency preservation).

### Conclusion
Normalization progresses from 1NF to 2NF/3NF/BCNF to reduce anomalies. Choose decomposition carefully to balance redundancy removal and dependency/lossless requirements.