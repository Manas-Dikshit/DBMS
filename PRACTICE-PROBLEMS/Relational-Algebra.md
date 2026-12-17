# Practice Problems — Relational Algebra

## Problem 1
**Schema:** `STUDENT(RollNo, Name, Dept)`, `COURSE(CCode, CName)`, `ENROLL(RollNo, CCode, Grade)`.
Find names of students enrolled in course `C101`.

**Solution:**
`π(Name)(σ(CCode='C101')(ENROLL ⋈ STUDENT))`
or
`π(Name)(STUDENT ⋈ (σ(CCode='C101')(ENROLL)))`

## Problem 2 (Left join idea)
List all students and their grades (if any) in `C101`:
`STUDENT ⟕(STUDENT.RollNo=ENROLL.RollNo ∧ CCode='C101') ENROLL` (expressed conceptually; in pure RA use theta join + outer join operator notation as per course).
