# December 2022 (SET 4) — Section B: Long Questions

## UNIT I

### Q2(a) — 4 Marks
**With a suitable example explain Generalization and Specialization concepts in Extended Entity Relationship Modelling.**

**Answer:**  
**Generalization (bottom-up):** Combines entity sets with common attributes into a higher-level superclass.  
*Example:* `SAVINGS_ACCOUNT(AccountNo, Balance, InterestRate)` and `CHECKING_ACCOUNT(AccountNo, Balance, OverdraftLimit)` → generalized to `ACCOUNT(AccountNo, Balance)` with subclasses Savings and Checking.

**Specialization (top-down):** Divides a superclass into subclasses by distinguishing features.  
*Example:* `PERSON(SSN, Name, Address)` specialized into `STUDENT(Major)`, `FACULTY(Rank, Salary)`. Constraints: disjoint/overlapping, total/partial control membership.



**Extra explanation:** In EER modelling, these two directions are complementary rather than contradictory. Generalization is useful when a designer first notices repeated attributes in several entity types and wants a cleaner conceptual model. Specialization is useful when a broad entity type has subgroups that need extra attributes or relationships. In examination answers, always name the superclass, list the subclasses, and state whether the hierarchy is disjoint/overlapping and total/partial; these details earn marking points.

---

### Q2(b) — 6 Marks
**Convert the given ER diagram into an equivalent relational diagram step by step.**  
*(Original ER diagram: Account, Branch, Customer, Loan with attributes/relationships — refer to original PDF page 5.)*

**Answer (methodical steps — apply to the given diagram):**
1. **Strong entities:** Create a relation for each strong entity with its simple attributes; choose primary key. Example: `BRANCH(BranchName PK, BranchCity, Assets)`, `CUSTOMER(CustomerID PK, CustomerName, Street, City)`.
2. **Weak entities (if any):** Include owner PK + partial key as PK of weak relation with FK to owner.
3. **1:N relationships:** Put PK of “one” side as **FK** in the “many” side relation (add relationship attributes to many side if any). Example: if Loan is many-to-one to Branch, add `BranchName FK` in `LOAN`.
4. **M:N relationships:** Create a **new relation** with PKs of both entities as FKs (composite PK) plus relationship attributes. Example: `BORROWER(CustomerID FK, LoanNumber FK, Date)` PK `(CustomerID,LoanNumber)`.
5. **1:1 relationships:** Add FK (unique) to one side (prefer total participation side) or merge if both total; or use separate relation.
6. **Multi-valued attributes:** Create separate relation with owner PK + multivalued attribute.
7. **Composite attributes:** Flatten into simple attributes (or keep structure by columns) in the same relation.
8. **Specialization/generalization:** Use subclass table approach or single table depending on constraints (if present).

*Since the exact diagram is not textually provided, list these steps and the resulting relations matching the diagram’s entities/relationships (Account, Branch, Customer, Loan) as per standard bank schema:* e.g. `ACCOUNT(AccountNumber PK, Balance, BranchName FK)`, `LOAN(LoanNumber PK, Amount, BranchName FK)`, `DEPOSITOR(CustomerID FK, AccountNumber FK, ...)`, `BORROWER(CustomerID FK, LoanNumber FK, ...)`, `BRANCH(...)`, `CUSTOMER(...)`. **Final answer should be the relational schema diagram/tables derived from the original ER diagram.**

---

### Q3(a) — 5 Marks
**Explain how database systems are better than traditional record-file systems in storing and managing records.** (same as 2025 Q3a)

**Answer:** DBMS overcomes file-system problems: redundancy/inconsistency, difficult access, data isolation, integrity and atomicity issues, poor concurrency, weak security, and program–data dependence. DBMS gives centralized data, constraints, SQL access, transactions (ACID), concurrency control, backup/recovery, authorization/views, and data independence — enabling reliable, efficient, multi-user data management.



**Extra explanation:** A file-based system often requires each application program to understand record layout, file location, and field order. If a field changes, several programs may fail or silently read wrong data. In contrast, a DBMS keeps schema information in the catalog and applications ask for data by name through SQL, so storage changes can be hidden from users.

---

### Q3(b) — 5 Marks
**Explain 3-tier architecture of database system with a neat and clean diagram. Explain the concept of data independence among different schemas in the schema architecture.** (as in 2023 Q3b)

**Answer:**  
**3-tier:** Presentation tier (UI) → Application tier (business logic/server) → Data tier (DBMS/database). Improves scalability, security, and maintainability.

**Data independence (three-schema):** **Logical** — change conceptual schema with minimal effect on external views/apps. **Physical** — change internal storage/indexes without changing conceptual schema. Mappings between schema levels enable this.



**Extra explanation:** A neat way to remember the three tiers is: presentation tier shows data, application tier processes rules, and data tier stores data. This is related to, but not identical to, the three-schema architecture: external, conceptual, and internal schemas describe data abstraction, while the three-tier architecture describes system deployment layers.

---

## UNIT II

### Q4(a) — 10 Marks
**Given schema S={Employee, Department, Project} with relations and FKs as stated. Write queries:**
1. RA: number of employees working in department named "Manufacturing".
2. RA: name of the boss of "Sbarama".
3. RA: Employee name, Department name and Project name in which he is a PI.
4. TRC: Department name and HoD name and his/her salary.
5. TRC: Project name, principal investigator (PI) name and cost of the project.

**Answer (using the given relation hints):**  
Employee(Emp#, Ename, Salary, Boss#, Address, Dept#); Department(Dept#, Dname, HoD, Location); Project(Proj#, Pname, PI, FundAgen, Cost). FKs: Employee.Dept#→Department.Dept#, Department.HoD→Employee.Emp#, Project.PI→Employee.Emp#, Employee.Boss#→Employee.Emp#.

1. **RA:**  
`DeptM ← σ_{Dname='Manufacturing'}(Department)`  
`Res ← π_{Dept#}(DeptM ⋈_{Dept#.Dept#=Employee.Dept#} Employee)`  
`Count ← {}_{ }G_{COUNT(Emp#)}(Res)` (or count tuples of employees in that dept): better: `π_{Ename}(Employee ⋈_{Dept#}(π_{Dept#}(σ_{Dname='Manufacturing'}(Department))))` gives employees; count = count of these. In pure RA:  
`T ← Employee ⋈ (π_{Dept#}(σ_{Dname='Manufacturing'}(Department)))` then `G_{COUNT(Emp#)→Num}(T)`.

2. **RA (boss of "Sbarama"):** Let S be employee named Sbarama: `Semp ← σ_{Ename='Sbarama'}(Employee)`. Boss is Employee whose Emp# = Semp.Boss#:  
`π_{Ename}(ρ_{Boss(Emp#,Ename,Salary,Boss#,Address,Dept#)}(Employee) ⋈_{Boss.Emp# = Semp.Boss#} Semp)` or simply:  
`π_{B.Ename}(Employee B ⋈_{B.Emp# = E.Boss#} (σ_{Ename='Sbarama'}(Employee) E))`.

3. **RA (Emp name, Dept name, Project name where he is PI):** Employee is PI of Project ⇒ Project.PI = Employee.Emp#:  
`π_{Ename, Dname, Pname}(Employee ⋈_{Employee.Emp# = Project.PI} Project ⋈_{Employee.Dept# = Department.Dept#} Department)` (assuming the question means projects where employee is PI; joins as above).

4. **TRC (Dept name, HoD name, HoD salary):**  
`{ t.Dname, e.Ename, e.Salary | t ∈ Department ∧ e ∈ Employee ∧ t.HoD = e.Emp# }`.

5. **TRC (Project name, PI name, cost):**  
`{ p.Pname, e.Ename, p.Cost | p ∈ Project ∧ e ∈ Employee ∧ p.PI = e.Emp# }`.

---

### Q5(a) — 5 Marks
**Why is Normalization of relations in a database necessary? With a suitable example explain 2nd NF, 3rd NF and BCNF.** (as 2023 Q4a)

**Answer:** Normalization removes redundancy and update/insert/delete anomalies using FDs. 2NF removes partial dependency on composite keys; 3NF removes transitive dependency of non-prime attributes; BCNF requires every non-trivial FD to have a superkey LHS (stricter). Examples as before (Enroll, Emp–Dept, R(S,C,I)).



**Extra explanation:** A relation with redundant data suffers three common anomalies: insertion anomaly (cannot store a fact without an unrelated fact), deletion anomaly (losing a fact unintentionally), and modification anomaly (same fact must be changed in many rows). Normalization targets these anomalies by decomposing the relation into smaller relations, each describing one theme.

---

### Q5(b) — 5 Marks
**Find the minimal set of FDs / Minimum Cover for:** \( F=\{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow AC,\ D\rightarrow E\} \). (same as 2023/2025 Q5b)

**Answer:** Minimal cover is **{A→B, AB→C, D→A, D→E}** (steps: RHS split gives D→A,D→C; D→C redundant via D→A→B→AB gives C).



**Extra explanation:** In the given FD set, `D→C` is redundant because `D→A` gives `A`, then `A→B` gives `B`, and with `A,B` available `AB→C` derives `C`. This is why the final minimal cover contains `D→A` and `D→E` but not `D→C`. Always verify minimal cover with closure tests: reduce RHS to one attribute, remove extraneous LHS attributes, then remove redundant FDs.

---

## UNIT III

### Q6(a) — 6 Marks
**What is the role of Transaction Processing Subsystem of DBMS? Explain the following concurrency control issues with suitable examples: 1. The Lost Update Problem. 2. Temporary or Dirty Read Problem.**

**Answer:** TPS ensures ACID via concurrency control (schedules, locks/protocols) and recovery (logs).  
1. **Lost update:** Two transactions read same X and write back based on old value ⇒ one update overwritten. Example: T1 reads X=100 adds 10 writes 110; T2 reads 100 adds 20 writes 120 ⇒ final 120 loses T1’s +10.  
2. **Dirty read:** T2 reads X written by uncommitted T1; if T1 aborts, T2 used invalid data. Example: T1 sets X=500 (uncommitted), T2 reads 500, T1 aborts restoring 400 ⇒ T2 acted on dirty value.



**Extra explanation:** Concurrency problems occur because transactions are interleaved at the operation level. A proper schedule must preserve the effect of some serial execution. Locking, timestamp ordering, or optimistic control prevents a transaction from overwriting or reading values that another transaction has not finished processing.

---

### Q6(b) — 4 Marks
**Disk blocks B=512, P=6, Pr=7, 30,000 EMPLOYEE records fixed length. Fields as given (total 116 bytes +1 deletion = 117? Or sum: 30+9+9+40+10+8+1+4+4+1 = 116). Primary index on SSN. Calculate (1) index blocks, (2) data blocks.**

**Answer:** Record size = 30+9+9+40+10+8+1+4+4+1 = 116 bytes. Records/block = floor(512/116)=4. Data blocks = ceil(30000/4)=7500. Index entry = SSN(9)+block pointer(6)=15 bytes. Entries/block = floor(512/15)=34. Index entries = 7500 ⇒ index blocks = ceil(7500/34)=221. **(1) 221 blocks, (2) 7500 blocks.**



**Extra explanation:** The calculation assumes unspanned fixed-length records, so a record cannot cross a block boundary. If variable-length records or spanning were allowed, the blocking factor calculation would change. In exams, state this assumption explicitly before computing records per block.

---

### Q7(a) — 5 Marks
**What is Physical Database Tuning? With a suitable example explain how Index Sequential Access Method (ISAM) improves the efficiency of retrieval of records from a record-file in DBMS.**

**Answer:** **Physical database tuning** adjusts physical design (indexes, partitioning, storage, buffers) to improve performance without changing logical schema.  
**ISAM:** records stored in key order with multi-level static indexes; to find a key, search indexes to locate the data block then search inside block — avoids full sequential scan (e.g. find SSN via index instead of checking 30,000 records sequentially). Overflow handling exists but improves access time in general.



**Extra explanation:** ISAM is static; inserts go to an overflow area and heavy overflow can reduce efficiency. B+ trees are dynamic alternatives that rebalance automatically. In exam answers, highlight that ISAM improves access because the index narrows the search to one block instead of scanning the whole file.

---

### Q7(b) — 5 Marks
**Consider the following schedule S… Test whether (1) schedule suffers from deadlock or not (2) schedule is 2-Phase Locked or not.** *(sequence faint in original scan — see PDF page 5.)*

**Answer:** Use method: list L/R/W/U in order, track lock acquisitions/releases per transaction, build wait-for if any request blocked ⇒ check cycles for deadlock; for 2PL check no lock acquired after any unlock per transaction. (Provide the reconstructed sequence from the original scan before finalizing.)



**Extra explanation:** For 2PL, write down each transaction's lock/unlock sequence separately. If a transaction acquires any lock after its first unlock, it violates 2PL. For deadlock, check whether one transaction waits for a lock held by another that is itself waiting in a cycle; no cycle means no deadlock.

---

## UNIT IV

### Q8(a) — 5 Marks
**What is Query Optimization? With a suitable diagram explain different components and their functions in Query Optimization Architecture.** (as before)

**Answer:** Process of choosing efficient execution plan; components: parser/translator, optimizer (heuristics + cost + catalog), execution engine, catalog/statistics. Diagram as in 2023 Q8a.



**Extra explanation:** Another way to describe optimizer components is: parser checks syntax, translator produces relational algebra, optimizer applies transformations and cost estimates, and executor runs the chosen physical operators. The catalog supplies table cardinality, available indexes, and selectivity information used in costing.

---

### Q8(b) — 5 Marks
**Explain how Data Warehousing Systems work.**

**Answer:** Data warehouses collect data from multiple operational sources via **ETL** (Extract, Transform, Load): extract data, clean/integrate/standardize it, load into warehouse. Data stored in subject-oriented, time-variant, non-volatile form (often star/snowflake). Users run **OLAP/BI queries** for analysis (roll-up, drill-down). Metadata and access tools support reporting; periodic refresh keeps data current for analysis (not real-time OLTP).



**Extra explanation:** ETL is central to warehousing: Extract pulls data from source systems, Transform cleans and standardizes it, and Load stores it in the warehouse. Operational databases focus on current transactions, whereas warehouses focus on integrated historical data for decision support.

---

### Q9(a) — 5 Marks
**Draw Query Tree for given A,B,Result and calculate memory space requirement during processing given attribute sizes and record counts (Employee 1000, Dept 20, Project 30).**

**Answer:**  
Given:
- A = π_{eno,edno,ename,dname,age}(Employee ⋈_{edno=dno} Department)
- B = π_{dname,pdno,allocation,pname}(Department ⋈_{dno=pdno} Project)
- Result = π_{eno,ename,dname,allocation,pname}(σ_{age<45}(A ⋈_{dno=pdno} B))

**Query tree (text):**
```
                        π_{eno,ename,dname,allocation,pname}
                                    \
                        σ_{age < 45}
                                    \
                    ⋈_{dno = pdno}  (join of A result and B result on dno)
                    /                              \
        (A: π eno,edno,ename,dname,age)        (B: π dname,pdno,allocation,pname)
                    \                              \
        ⋈_{edno=dno}                          ⋈_{dno=pdno}
        /            \                        /            \
    Employee        Department            Department      Project
```

**Attribute sizes:** eno10, age2, ename30, dno10, edno10, dname20, pdno10, allocation30, pname25.

**Tuple sizes (approx):**
- Employee tuple: eno(10)+edno(10)+ename(30)+... but given relation has those attrs in context; assume Employee provides eno,edno,ename,age etc., Dept gives dno,dname. Compute stepwise:
- A attributes: eno,edno,ename,dname,age ⇒ size = 10+10+30+20+2 = 72 bytes/tuple. Employee has 1000 rows, Department 20; join Employee⋈Dept on edno=dno gives up to 1000 (if each emp has a dept) tuples ⇒ A has ~1000 tuples, size ~72 KB.
- B attributes: dname,pdno,allocation,pname ⇒ 20+10+30+25 = 85 bytes/tuple. Dept 20, Project 30 joined on dno=pdno ⇒ up to 30 tuples (if projects linked) ⇒ B has ~30 tuples, size ~2.55 KB.
- A⋈_{dno=pdno} B: join A (has edno/dno? written edno in A but says `dno=pdno` in final join — likely A has dno, B has pdno/dno linked; assume join on department key dno) gives combined attrs from A union B minus join key duplication: A gives eno,edno,ename,dname,age; B gives dname,pdno,allocation,pname ⇒ result before projection has eno,edno,ename,dname,age,pdno,allocation,pname. Size ~10+10+30+20+2+10+30+25 = 137 bytes/tuple. Estimated joined tuples: roughly min related ones, say ~1000 in worst naive but better use given counts: A gives 1000 (employees) linked to depts, B gives projects per dept (30 total) ⇒ join gives ~number of (emp,project-in-same-dept) which could be larger; but exam expects formulaic: compute sizes of intermediate relations A,B and the join result size estimate.
- A: 1000 tuples × 72 bytes = 72,000 bytes.
- B: 30 tuples × 85 bytes = 2,550 bytes.
- After σ_{age<45} on A (assume some fraction, say half) ~500 tuples ×72 = 36,000 bytes, joined with B (30) ⇒ up to 500×30 but more tightly by dno matches: roughly estimated ~ (500 emp-tuples relevant) joined to their dept’s projects (avg 30/20=1.5) ⇒ ~750 tuples ×137 bytes ≈ 102,750 bytes. Final projection gives eno,ename,dname,allocation,pname = 10+30+20+30+25 = 115 bytes/tuple.

**Exam-style concise answer:** “A has 1000×72B=72KB, B has 30×85B=2.55KB. Join A⋈B on dno produces tuples of size 137B; with ~1000×1 (avg) matches ~137KB intermediate, after σ_{age<45} (say 50%) and projection to 115B gives ~57.5KB result. (Exact depends on join selectivity.)”

---

### Q9(b) — 5 Marks
**Write a note on NoSQL Database.**

**Answer:** **NoSQL databases** are non-relational data stores designed for large-scale, distributed, and flexible data needs. They support models such as **key-value**, **document**, **column-family**, and **graph**. Key features: **schema flexibility**, **horizontal scalability**, high availability, and often **BASE** (Basically Available, Soft state, Eventually consistent) rather than strict ACID in some systems. They are used in web apps, big data, real-time analytics, and IoT where scalability and variety matter more than complex joins/strict transactions (though some offer tunable consistency). Examples: Redis, MongoDB, Cassandra, Neo4j.


**Extra explanation:** NoSQL systems are not a single product or model. Key-value, document, column-family, and graph stores solve different problems. The common design goal is scalability and flexibility for data that does not fit neatly into a fixed relational schema or extremely large distributed workload.
