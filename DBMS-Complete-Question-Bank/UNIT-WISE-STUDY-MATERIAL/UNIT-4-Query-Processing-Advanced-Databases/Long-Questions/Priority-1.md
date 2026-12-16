# Unit 4 — Long Questions (Priority 1)

## Q1) What is Query Optimization? Explain its components and functions with a suitable diagram. (5–8 marks)

### Introduction
**Query optimization** is the process of choosing the most efficient execution strategy (query execution plan) for a given query. Since many equivalent relational algebra expressions/plans exist, the DBMS optimizer selects one with lower estimated cost (I/O, CPU, memory).

### Definition
**Query optimization** is the activity of transforming a query into an equivalent form and selecting a physical plan that minimizes resource usage and response time while producing the same result.

### Components (typical)
1. **Parser and translator:** Checks syntax, validates schema, produces an initial internal representation (e.g., relational algebra/tree).
2. **Query optimizer:** Generates equivalent plans, estimates costs using statistics (catalog), applies heuristics/rules and/or cost models, chooses best plan.
3. **Execution engine (query executor):** Executes the chosen plan using operators (scan, index, join methods, sort, etc.).

### Functions of query optimizer
- **Equivalent transformations:** Apply algebraic rules (selection/projection pushdown, join reordering, associativity/commutativity where valid).
- **Plan generation:** Create alternative logical/physical plans (different join orders, join algorithms like nested loop/hash/merge).
- **Cost estimation:** Estimate tuples, disk blocks, CPU cost using metadata (table sizes, indexes, selectivity).
- **Plan selection:** Pick plan with lowest estimated cost.
- **Heuristic optimization:** Use rules of thumb (e.g., do selections early).
- **Cost-based optimization:** Compare estimated costs of multiple plans.

### Diagram (conceptual flow)
```mermaid
flowchart LR
    A[SQL Query] --> B[Parser & Translator]
    B --> C[Initial Query Tree / RA]
    C --> D[Optimizer<br/>Heuristics + Cost Estimation]
    D --> E[Optimal Execution Plan]
    E --> F[Query Executor]
    F --> G[Result]
    H[(System Catalog<br/>Stats, Indexes)] --> D
```

### Example (idea)
A join of three tables with a selective condition on one table: optimizer may push the selection down, choose an index scan, and select join order to reduce intermediate results.

### Conclusion
Query optimization improves performance by systematically exploring equivalent plans and selecting a low-cost execution strategy using catalog statistics, heuristics, and cost models.

---

## Q2) Explain heuristic-based query optimization with a suitable example and query tree. (5–8 marks)

### Introduction
**Heuristic (rule-based) optimization** uses a fixed set of rules to transform a query tree into a more efficient form without extensive cost estimation. It is fast and commonly applied as a first step (often combined with cost-based methods later).

### Common heuristics
1. Perform **selection (σ)** as early as possible (selection pushdown) to reduce tuple count.
2. Perform **projection (π)** early to reduce attributes (and intermediate width).
3. Combine cascaded selections/projections into one when possible.
4. Compute the **smallest intermediate results first** (reorder joins carefully, often pushing filters).
5. Avoid Cartesian products if possible; use joins with conditions.
6. Store common subexpressions logically (conceptually) when repeated.

### Example
Consider relations: `STUDENT(RollNo, Name, DeptID)`, `DEPT(DeptID, DName)`, query: names of students in department ‘CSE’.

SQL (idea): `SELECT Name FROM STUDENT S, DEPT D WHERE S.DeptID=D.DeptID AND D.DName='CSE';`

**Initial query tree (conceptual):**
- π_{Name}
  - σ_{D.DName='CSE'}
    - ⋈_{S.DeptID=D.DeptID}
      - STUDENT (S)
      - DEPT (D)

**After heuristics (push selection down):**
- π_{Name}
  - ⋈_{S.DeptID=D.DeptID}
    - STUDENT (S)
    - σ_{DName='CSE'}(DEPT (D))

This reduces `DEPT` rows before the join, lowering cost.

### Query tree (ASCII sketch)
```
                π_Name
                   \
                    ⋈ (S.DeptID=D.DeptID)
                   / \
              STUDENT   σ_{DName='CSE'}
                         \
                         DEPT
```

### Advantages
- Simple, fast, does not always need detailed statistics.
- Often produces good plans for typical queries.

### Limitations
- May not find the globally optimal plan (no cost comparison among all alternatives).
- Order of joins may still be poor without cost-based tuning.

### Conclusion
Heuristic optimization improves query trees by applying rules like early selection and projection, producing a more efficient logical plan before (or instead of) detailed cost-based search.