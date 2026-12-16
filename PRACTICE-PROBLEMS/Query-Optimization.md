# Practice Problems — Query Optimization

## Problem 1: Heuristic transformation
Query (conceptual): Find names of students in dept 'CSE' who scored grade 'A' in course 'C101'.
Relations: `STUDENT(RollNo,Name,Dept)`, `ENROLL(RollNo,CCode,Grade)`.

**Initial (rough):** π_{Name}(σ_{Dept='CSE' ∧ CCode='C101' ∧ Grade='A'}(STUDENT ⋈ ENROLL))

**Heuristics:**
- Push selections: σ_{Dept='CSE'}(STUDENT) ⋈ σ_{CCode='C101' ∧ Grade='A'}(ENROLL)
- Then join, then π_{Name}.
**Optimized idea:** `π_{Name}(σ_{Dept='CSE'}(STUDENT) ⋈ σ_{CCode='C101' ∧ Grade='A'}(ENROLL))`

This reduces sizes before join.
