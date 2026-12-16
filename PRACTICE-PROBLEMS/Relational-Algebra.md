# Practice Problems — Relational Algebra

## Problem 1
**Schema:** `STUDENT(RollNo, Name, Dept)`, `COURSE(CCode, CName)`, `ENROLL(RollNo, CCode, Grade)`.
Find names of students enrolled in course `C101`.

**Solution:**
`π_{Name}(σ_{CCode='C101'}(ENROLL ⋈ STUDENT))`
or
`π_{Name}(STUDENT ⋈ (σ_{CCode='C101'}(ENROLL)))`

## Problem 2 (Left join idea)
List all students and their grades (if any) in `C101`:
`STUDENT ⟕_{STUDENT.RollNo=ENROLL.RollNo ∧ CCode='C101'} ENROLL` (expressed conceptually; in pure RA use theta join + outer join operator notation as per course).
