# Practice Problems — Normalization

## Problem 1: 2NF
**Given:** `Enroll(StudentID, CourseID, StudentName, Grade)`, key `(StudentID, CourseID)`, FD `StudentID → StudentName`.
- **Issue:** `StudentName` depends on part of key (partial dependency) → not in 2NF.
- **Decompose:** `Student(StudentID, StudentName)`, `Enroll(StudentID, CourseID, Grade)`. Now both in 2NF/3NF (given FDs).

## Problem 2: 3NF
**Given:** `Emp(EmpID, EmpName, DeptID, DeptName)`, `EmpID→DeptID, DeptID→DeptName`.
- **Issue:** Transitive dependency `EmpID → DeptID → DeptName`.
- **Decompose:** `Emp(EmpID, EmpName, DeptID)`, `Dept(DeptID, DeptName)`. Both in 3NF.

## Problem 3: BCNF
**Given:** `R(Student, Course, Instructor)`, FDs `{(Student,Course)→Instructor, Instructor→Course}`.
- **Keys:** `(Student,Course), (Student,Instructor)`.
- **Violation:** `Instructor→Course` but Instructor not a superkey.
- **Decompose:** `R1(Instructor, Course)` (key Instructor), `R2(Student, Instructor)` (key (Student,Instructor)). Check FDs satisfied; decomposition is lossless by common test (shared attr is key of R1).
