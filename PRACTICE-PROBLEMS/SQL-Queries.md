# Practice Problems — SQL Queries

## Example 1
Schema: `EMP(EmpID, Name, DeptID, Salary)`, `DEPT(DeptID, DName)`.
Find names of employees in department 'IT' with salary > 50000.

```sql
SELECT E.Name
FROM EMP E
JOIN DEPT D ON E.DeptID = D.DeptID
WHERE D.DName = 'IT' AND E.Salary > 50000;
```

## Example 2
Find departments having more than 5 employees.

```sql
SELECT DeptID, COUNT(*) AS EmpCount
FROM EMP
GROUP BY DeptID
HAVING COUNT(*) > 5;
```
