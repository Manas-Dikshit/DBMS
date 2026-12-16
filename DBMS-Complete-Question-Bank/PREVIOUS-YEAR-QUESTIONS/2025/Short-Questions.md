# December 2025 (SET 1) — Section A: Compulsory Short Questions (10 × 2)

## Q1. What are participation constraint and cardinality ratio? (2 marks)
**Participation constraint:** Specifies whether **every** entity in an entity set must participate in a relationship set.
- **Total (mandatory) participation:** Every entity must participate (shown by a double line in ER diagrams). Example: Every employee must work for some department.
- **Partial (optional) participation:** Some entities may not participate (single line). Example: Not every employee must manage a department.

**Cardinality ratio:** Specifies the **maximum** number of relationship instances an entity can participate in. Common forms: **1:1, 1:N, M:N**. Example: One department can have many employees (1:N); students enroll in many courses and courses have many students (M:N).

---

## Q2. Explain the difference between Identifying Relationship and Strong Relationship. (2 marks)
| Identifying Relationship | Strong (Non-identifying) Relationship |
|---|---|
| Links a **weak entity** to its **owner (strong) entity**; weak entity’s identity depends on the owner. | Links two **strong entities** (or entities that do not depend on owner for identity). |
| Shown with a **double diamond** in ER notation (common). | Shown with a **single diamond**. |
| Used in mapping: owner’s PK becomes part of weak entity’s PK. | Foreign key placed based on cardinality/participation rules. |
| Example: `DEPENDENT` identified by `EMPLOYEE` via identifying relationship. | Example: `EMPLOYEE` works in `DEPARTMENT`. |

---

## Q3. Consider relation EMP(Eid, Dept, Salary). Find the average salary in each department using Relational Algebra. (2 marks)
Use the **aggregate/grouping** form in relational algebra (as commonly written in exams):  
\( \mathcal{G}_{\text{Dept},\; \text{AVG}(\text{Salary}) \rightarrow \text{AvgSal}}(\text{EMP}) \)

Alternatively in some texts: \( {}_{\text{Dept}}\mathcal{G}_{\text{AVG(Salary)}}(\text{EMP}) \). The standard answer expects grouping by `Dept` with aggregate `AVG(Salary)`.

---

## Q4. Relation SALES(Cust, Prod, Qty, Price) stores one row per product purchased in an order. Use generalized projection operator of Relational Algebra to retrieve total revenue (sum of Qty × Price) per customer. (2 marks)
\( \pi_{\text{Cust},\; \text{SUM}(\text{Qty}\times\text{Price}) \rightarrow \text{Revenue}}(\text{SALES}) \) in generalized projection/aggregation notation, or more explicitly:  
\( {}_{\text{Cust}}\mathcal{G}_{\text{SUM}(\text{Qty}*\text{Price}) \rightarrow \text{Revenue}}(\text{SALES}) \).

(Exam answer: apply aggregation with expression `Qty*Price` grouped by `Cust` giving `Revenue = SUM(Qty*Price)`.)

---

## Q5. A relation R(A, B, C, D) has functional dependencies: A → B, B → C, and A,D → C. Find a candidate key. (2 marks)
Compute closures:
- \( A^+ = \{A, B, C\} \neq \{A,B,C,D\} \)
- \( D^+ = \{D\} \)
- \( AD^+ = (A^+ \cup D^+)^? \) stepwise: start {A,D}; from A→B get {A,D,B}; from B→C get {A,D,B,C} → now has C; check A,D→C already satisfied. So \( AD^+ = \{A,B,C,D\} \).
Check minimality: removing A gives \( D^+=\{D\}\neq all\); removing D gives \( A^+=\{A,B,C\}\neq all\).  
**Candidate key = {A, D}.**

---

## Q6. In a relation R(P, Q, R, S) with functional dependencies: P → Q, Q → R, and (P, R) → S, find the closure of (P), i.e. P⁺. (2 marks)
\( P^+ = \{P\} \) (start).  
P → Q ⇒ \( P^+ = \{P,Q\} \).  
Q → R ⇒ \( P^+ = \{P,Q,R\} \).  
(P,R) → S: now {P,R} ⊆ \( P^+ \) ⇒ add S ⇒ \( P^+ = \{P,Q,R,S\} \).  
**Thus \( P^+ = \{P,Q,R,S\} \) (P is a candidate key).**

---

## Q7. Which schedule property guarantees that the outcome is equivalent to some serial execution of the same transactions? (2 marks)
**Serializability** (specifically, a **serializable schedule**). In practice exams expect: **Conflict serializability** or **View serializability** guarantees equivalence to some serial schedule; the standard answer is: **“A serializable schedule guarantees that its outcome is equivalent to some serial execution of the same transactions.”**

---

## Q8. Draw Query Tree of the following Relational Algebra statement: (2 marks)
Given:
\( \sigma_{\text{project.start\_date} > '11-09-2010'}\left(\pi_{\text{pname,dno,allocation,pname}}(\text{Department} \bowtie_{\text{dno=pdno}} \text{Project})\right) \)

**Query tree (text/ASCII):**
```
                π (pname, dno, allocation, pname)
                                \
                    σ (project.start_date > '11-09-2010')
                                    \
                        ⋈ (dno = pdno)
                        /              \
                Department              Project
```
(If your course notation writes the condition inside σ on the joined attributes, this tree matches the given expression.)

---

## Q9. Define Online Analytical Processing (OLAP). (2 marks)
**OLAP (Online Analytical Processing)** is a category of software/tools that allows users to interactively analyze multidimensional data from multiple perspectives. It supports operations such as **roll-up, drill-down, slice, dice, and pivot** to help in decision-making, trend analysis, and business intelligence over historical/summarized data (typically from data warehouses).

---

## Q10. What is a Spatial Database and where is it used? (2 marks)
A **spatial database** is a database system optimized to store, query, and manipulate data related to objects in **geometric or geographic space** (points, lines, polygons, coordinates). It supports spatial data types and operations (e.g., distance, intersection, containment).  
**Used in:** GIS applications, map services, location-based services, urban planning, navigation systems, and environmental/resource management.
