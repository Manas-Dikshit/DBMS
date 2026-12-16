# December 2023 (SET 3) — Section B: Long Questions

## UNIT I

### Q2(a) — 5 Marks
**Draw a three-level architecture of Database with description. Explain how databases are different from traditional File-Based Systems.**

**Answer:**  
**Three-level (three-schema) architecture:**
```mermaid
flowchart TB
    EV1[External Level<br/>User Views] --> CS[Conceptual Level<br/>Logical Schema]
    EV2[External Level<br/>User Views] --> CS
    CS --> IS[Internal Level<br/>Physical Schema]
    IS --> DB[(Stored Data)]
```
- **External level:** Multiple user views (what each user/application sees).
- **Conceptual level:** Community view — full logical structure, entities, relationships, constraints (independent of storage).
- **Internal level:** Physical storage — files, indexes, record layout, access paths.

**Description:** Mappings between levels provide **data independence** (external–conceptual, conceptual–internal).

**DBMS vs File-Based Systems:** File systems have redundancy, inconsistency, weak integrity/security, poor concurrency, program–data dependence, and difficult ad-hoc access. DBMS provides centralized control, reduced redundancy, constraints, transactions, concurrency control, backup/recovery, and data independence with query languages.



**Extra explanation:** Data independence is the main purpose of separating schema levels. If storage changes but conceptual schema stays, physical data independence protects application programs. If the logical design changes but external schemas can remain stable, logical data independence protects user views.

---

### Q2(b) — 5 Marks
**Why ER/EER schema doesn't have exact conversion of relational schema? With suitable example explain how to map the following ER/EER components to relational schema components: 1. n-ary relationships. 2. Generalization and Specialization.**

**Answer:**  
ER/EER is a **conceptual** model (rich semantics: categories, inheritance, multi-valued attrs in notation) while relational model has **relations, attributes, keys, FKs** with limited direct constructs. So mapping uses **rules/choices** (e.g. how to represent subclasses, multi-valued attrs) — not always a single unique mechanical result; design decisions (merge, separate tables) affect schema. Also some constraints (complex participation) may need extra tables or checks.

1. **n-ary relationships:** Create a new relation with **PKs of all participating entities as foreign keys** plus relationship attributes. PK is usually the **combination of all these FKs** (unless cardinality gives another key).  
   *Example:* Ternary `WorksOn(Emp, Project, Dept, Hours)` → table `WorksOn(EmpID, ProjID, DeptID, Hours)` PK `(EmpID,ProjID,DeptID)`.

2. **Generalization and Specialization:**  
   - **Subclass relations:** `Super(PK, common...)`, `Sub(PK FK→Super, specific...)` for each subclass.  
   - **Single relation:** one table with type attribute and nullable subclass columns (disjoint, few subclasses).  
   - **Total disjoint merged:** one table per subclass with all attributes (careful).  
   *Example:* `EMP(EmpID,Name)`, `TECH(EmpID FK, Skill)`, `MGR(EmpID FK, Budget)`.



**Extra explanation:** Mapping is not always one-to-one because ER/EER can express semantic ideas directly, while the relational model represents everything through relations and keys. For example, an `n`-ary relationship becomes a new relation with participant keys; subclass hierarchies may become several tables or one table depending on completeness and disjointness.

---

### Q3(a) — 5 Marks
**Why are Entity-Relationship (ER) models called conceptual database models? Explain different terminologies used in Entity-Relationship Models.**

**Answer:**  
ER models are called **conceptual** because they describe data requirements in terms of real-world **entities, relationships, and attributes** at a high level, **independent of DBMS and physical storage**. They are used for communication and design before logical/physical modelling.

**Terminologies:** **Entity** (distinguishable object), **Entity set** (collection of similar entities), **Attribute** (property; simple/composite, single/multi-valued, derived, key), **Key attribute** (uniquely identifies entity), **Relationship** (association among entities), **Relationship set**, **Degree** (number of participant entity types), **Cardinality ratio** (1:1,1:N,M:N), **Participation constraint** (total/partial), **Weak entity** (depends on owner, has partial key), **Identifying relationship** (links weak entity to owner).



**Extra explanation:** ER terminology should be used carefully: an entity type is a schema-level description, an entity is an instance, and an entity set is a collection of instances of that type. Likewise, a relationship type describes an association, while a relationship instance connects particular entities.

---

### Q3(b) — 5 Marks
**Explain 3-tier architecture of database system with a neat and clean diagram. Explain the concept of data independence among different schemas in the schema architecture.**

**Answer:**  
**3-tier architecture (common in applications):**
```mermaid
flowchart TB
    C[Presentation Tier<br/>Client/UI] --> A[Application Tier<br/>Application Server/Logic]
    A --> D[Data Tier<br/>Database Server + DBMS]
```
- **Presentation tier:** User interface.
- **Application tier:** Business logic, validates requests, talks to DB.
- **Data tier:** Manages data storage, queries, transactions.

(Related to three-schema: external/conceptual/internal are schema levels; 3-tier is system architecture layering.)

**Data independence (from three-schema):** **Logical data independence** — change conceptual schema (e.g. add attribute, split relation) without changing external schemas/applications (as much as possible). **Physical data independence** — change internal storage (indexes, file organization) without changing conceptual schema. Achieved by mappings between external↔conceptual and conceptual↔internal.



**Extra explanation:** In practical systems, a browser is in the presentation tier, application server code is in the application tier, and a database server such as Oracle, SQL Server, or PostgreSQL is in the data tier. This separation supports security because clients cannot directly manipulate storage.

---

## UNIT II

### Q4(a) — 5 Marks
**Why is Normalization of relations in a database necessary? With a suitable example explain 2nd NF, 3rd NF and BCNF.**

**Answer:**  
**Normalization** reduces **data redundancy** and avoids **update anomalies**: **insertion** (cannot insert fact without another), **deletion** (lose unintended facts), **modification** (must update many rows). It uses FDs/MVDs to decompose into well-structured relations.

- **2NF:** In 1NF and **no non-prime attribute partially dependent** on any candidate key (relevant if key composite).  
  *Example:* `Enroll(SID,CID,SName,Grade)`, key (SID,CID), `SID→SName` ⇒ partial; split into `Student(SID,SName)`, `Enroll(SID,CID,Grade)`.

- **3NF:** In 2NF and **no transitive dependency** of non-prime on key (or: for every non-trivial `X→A`, X superkey or A prime).  
  *Example:* `Emp(EID,EName,DeptID,DeptName)`, `EID→DeptID, DeptID→DeptName` ⇒ split into `Emp(EID,EName,DeptID)`, `Dept(DeptID,DeptName)`.

- **BCNF:** For every non-trivial `X→A`, **X is a superkey** (stricter than 3NF in some cases).  
  *Example:* `R(S,C,I)`, FDs `(S,C)→I, I→C` ⇒ I→C violates BCNF (I not superkey); decompose to `R1(I,C), R2(S,I)`.



**Extra explanation:** While decomposing, always check whether the decomposition is lossless and, if required, dependency preserving. Lossless join ensures no spurious tuples appear after rejoining; dependency preservation ensures constraints can be checked without expensive joins.

---

### Q4(b) — 5 Marks
**What is Relational Algebra? With suitable examples explain the following operators used in Relational Algebra: Selection, Generalized Projection, Natural Join, Rename.**

**Answer:**  
**Relational algebra** is a **procedural** query language: operations take relations as input and produce relations as output (closure property).

1. **Selection (σ):** Chooses tuples satisfying a condition. \( \sigma_{\text{Salary}>50000}(\text{EMP}) \).
2. **Generalized projection (π):** Projects attributes and allows expressions. \( \pi_{\text{EID, Salary*12 AS Annual}}(\text{EMP}) \).
3. **Natural join (⋈):** Joins relations on **equality of all common attributes**, then removes duplicate common columns. \( \text{EMP} \bowtie \text{DEPT} \) joins on common attribute name(s) like DeptID.
4. **Rename (ρ):** Renames relation and/or attributes. \( \rho_{E(\text{ID},\text{Name})}(\text{EMP}) \) or \( \rho_{S}(\text{EMP}) \).



**Extra explanation:** Relational algebra is procedural because the user or optimizer states an order of operations. SQL is declarative: the user states the result condition, and the DBMS chooses the operation order. Relations remain relations after every operator, which is called the closure property.

---

### Q5(a) — 5 Marks
**Given REL(P,Q,R,S,T,U,V,W,X), FD = {PQ→R, QS→TU, PS→VW, P→X}. Determine maximum normal form (assume no multivalued attributes). Normalize step-by-step to highest NF.**

**Answer:**  
**Keys:** Find closure of PQ: \( (PQ)^+ = \{P,Q,R\} \) (PQ→R). Need S,T,U,V,W,X? From QS need S; from PS need S. Try P,Q,S: \( (PQS)^+ = \{P,Q,S,R,T,U,V,W,X\} \) using PQ→R, QS→TU, PS→VW, P→X. Yes. Minimal? Try removing Q: \( (PS)^+ = \{P,S,V,W,X\} \) no. Removing S: \( (PQ)^+ \) missing S,T,U,V,W,X. So **candidate key {P,Q,S}** (prime: P,Q,S).

**FDs summary:** PQ→R (ok if PQ determines R; PQ is subset related to key), QS→TU (QS part of key context? QS is part of {P,Q,S} not superkey alone but in combination; violates BCNF/3NF style?), PS→VW, P→X. Check each:
- PQ→R: LHS not superkey? {P,Q}^+ gives {P,Q,R,X} not all ⇒ not superkey, and R not prime? R not in {P,Q,S} ⇒ violates BCNF (and 3NF unless RHS prime). So not in BCNF.
- QS→TU: {Q,S}^+ gives {Q,S} only ⇒ not superkey, T,U non-prime ⇒ violation.
- PS→VW: {P,S}^+ gives {P,S,V,W,X} (via PS→VW and P→X) — so {P,S} determines V,W,X; is {P,S} superkey? gives V,W,X but missing Q,R,T,U ⇒ no, not superkey. VW non-prime ⇒ violation.
- P→X: P^+ gives {P,X} ⇒ not superkey, X non-prime ⇒ violation.

So **1NF only** (or at most violating up to BCNF strongly). **Maximum NF is 1NF** (since many violations; no composite partial issues stated except via keys but main issues are BCNF violations).

**Normalization (stepwise, to BCNF):**
1. **Decompose on P→X (X not prime, P not superkey):** R1(P,X), R2(P,Q,R,S,T,U,V,W). FDs in R2: PQ→R, QS→TU, PS→VW.
2. In R2, key becomes related to {P,Q,S}? (P→X moved) so in R2 closure of {P,Q,S}: gives P,Q,S,R,T,U,V,W all except? R2 has no X, has others: PQ→R, QS→TU, PS→VW ⇒ {P,Q,S}^+ = {P,Q,S,R,T,U,V,W}. Yes key {P,Q,S}.
   - PQ→R: {P,Q}^+ in R2 is {P,Q,R} ⇒ not superkey, R non-prime ⇒ violate BCNF. Decompose into R2a(P,Q,R), R2b(P,Q,S,T,U,V,W).
3. R2b has FDs QS→TU, PS→VW, key {P,Q,S}.
   - QS→TU: {Q,S}^+ gives {Q,S,T,U}? QS→TU gives T,U ⇒ {Q,S,T,U} not all {P,Q,S,T,U,V,W} ⇒ not superkey ⇒ decompose into R2b1(Q,S,T,U), R2b2(P,Q,S,V,W).
4. R2b2 has FD PS→VW, key {P,Q,S}. {P,S}^+ gives {P,S,V,W} not all ⇒ decompose into R2b2a(P,S,V,W), R2b2b(P,Q,S).

**Final relations (BCNF):** R1(P,X), R2a(P,Q,R), R2b1(Q,S,T,U), R2b2a(P,S,V,W), R2b2b(P,Q,S). (Check each: keys make LHS superkeys.) This is a lossless-join decomposition in steps (common method); dependency preservation may be lost (some FDs like QS→TU became cross-relation in effect? QS→TU is enforced inside R2b1 — OK if we join carefully, but original FDs: QS→TU is satisfied in R2b1.)

**Answer summary:** Max NF is 1NF. After BCNF decomposition: {R1(P,X), R2a(P,Q,R), R2b1(Q,S,T,U), R2b2a(P,S,V,W), R2b2b(P,Q,S)}.



**Extra explanation:** To compute candidate keys quickly, start with attributes that do not appear on the right side of any FD, because they must be part of every key. Then compute closures by repeatedly applying FDs until no new attribute is added.

---

### Q5(b) — 5 Marks
**Find the minimal set of FDs / Minimum Cover for:** \( F=\{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow AC,\ D\rightarrow E\} \)

**Answer:** Same as 2025 Q5(b):  
Step 1: RHS single ⇒ {A→B, AB→C, D→A, D→C, D→E}.  
Step 2: AB→C not reducible.  
Step 3: D→C redundant because D→A, A→B, AB→C derive C? D^+ gives A then B then AB gives C. Yes. Remove D→C. Others kept.  
**Minimal cover = {A→B, AB→C, D→A, D→E}.**



**Extra explanation:** The redundant `D→C` is removed only after `D→C` is derived from `D→A`, `A→B`, and `AB→C`. If the order of steps changes, the final equivalent minimal cover should still have the same closure as the original FD set.

---

## UNIT III

### Q6(a) — 6 Marks
**What is the role of Transaction Processing Subsystem of DBMS? Explain the following issues with a suitable example: 1. The Lost Update Problem. 2. Temporary or Dirty Read Problem.**

**Answer:**  
**Role of Transaction Processing Subsystem (TPS):** Manages execution of transactions to ensure **ACID** properties. It handles **concurrency control** (scheduling, locking/timestamps) so concurrent transactions run correctly, and **recovery** (logging, rollback/redo) to handle failures. It ensures consistency, isolation, atomicity support, and durability coordination.

1. **Lost Update Problem:** Two transactions read the same item and update it based on the old value; the later write overwrites the earlier, losing it.  
   *Example:* X=100. T1 reads X, plans X:=110. T2 reads X, plans X:=120. T2 writes X=120 (commits). T1 writes X=110 (overwrites) ⇒ final 110, but 120 update lost (should be 130 in effect).

2. **Temporary (Dirty) Read Problem:** A transaction reads data written by another uncommitted transaction; if that transaction aborts, the read value was never valid.  
   *Example:* T1 writes X=500 (not committed). T2 reads X=500 and uses it. T1 aborts, X restored to 400. T2 used dirty data ⇒ inconsistency.



**Extra explanation:** Logs are central to recovery: undo entries help remove uncommitted changes, while redo entries reapply committed changes after a crash. Checkpoints reduce the amount of log that must be scanned during restart.

---

### Q6(b) — 4 Marks
**Disk: block B=512 bytes, block pointer P=6 bytes, record pointer Pr=7 bytes. File: 30,000 EMPLOYEE records, fixed length. Fields: Name 30, SSN 9, DeptCode 9, Address 40, Phone 10, BirthDate 8, Sex 1, JobCode 4, Salary 4, plus 1-byte deletion marker. Primary index on SSN. Calculate: (1) total blocks for index table, (2) total blocks for whole file.**

**Answer:**  
Record size = 30+9+9+40+10+8+1+4+4 + 1 (deletion) = 116 bytes.
Number of records = 30,000.

(1) **Data file blocks (for part 2):** Blocking factor bf_data = floor(512 / 116) = floor(4.41) = 4 records/block. Blocks = ceil(30000 / 4) = ceil(7500) = **7500 blocks**.

Primary index: index entry = (SSN value + pointer to data block). SSN = 9 bytes, pointer P = 6 bytes ⇒ entry size = 15 bytes. Blocking factor bf_index = floor(512 / 15) = floor(34.13) = 34 entries/block. Number of index entries = number of data blocks (one per block, primary index on ordering key) = 7500. Index blocks = ceil(7500 / 34) ≈ ceil(220.59) = **221 blocks**.

**Answers:** (1) Index table needs **221 blocks** (approx). (2) Data file needs **7500 blocks**.

(If primary index is dense by some definition in this course use different assumption, but standard: primary index has one entry per data block → 221 blocks.)



**Extra explanation:** Notice that `Pr` is not needed for a primary index calculation because a primary index points to data blocks, not directly to records. A secondary dense index pointing to records would use record pointers instead.

---

### Q7(a) — 5 Marks
**What is Database Indexing? With a suitable example explain how Index Sequential Access Method (ISAM) improves the efficiency of retrieval of records from a record-file in DBMS.**

**Answer:**  
**Database indexing** is a technique to speed up data retrieval by creating an auxiliary structure (index) that maps key values to record locations, avoiding full table scans.

**ISAM (Indexed Sequential Access Method):** Stores records in **key order** in data blocks and builds a **static multi-level index** (e.g. track index, cylinder index) pointing to data blocks. Supports:
- **Sequential access** in key order.
- **Indexed (direct) access:** search index levels to find the block, then search within block. This is faster than scanning all records.
- **Overflow areas** handle insertions (can cause degradation).  
*Example:* File ordered by SSN; index points to blocks. To find SSN=12345, search top index → find relevant block → search block (or do binary search) instead of reading all 7500 blocks.



**Extra explanation:** Dense indexes contain an entry for every search-key value, while sparse indexes contain one entry per data block. ISAM belongs to the indexed-sequential family and is most useful when the file is relatively stable after initial loading.

---

### Q7(b) — 5 Marks
**Consider schedule S with operations L,R,W,U and transaction subscripts (as given). Test whether: 1. Schedule suffers from deadlock or not. 2. Schedule is 2-Phase Locked or not.**  
*(Transcribed as best from text; verify last unlock if critical.)*

Given:  
S: L1(X);L1(Y);R1(X);W1(Y);L1(Z); W1(Z);L2(X);W2(X);L2(Z);R2(Z); U1(X);U1(Y);U2(X);U2(Z);U1(Y) (note: last is U1(Y) again in text — possibly U1(Z)? check carefully.)

But better use the user’s text:
“L1(X);L1(Y);R1(X);W1(Y);L1(Z); W1(Z);L2(X);W2(X);L2(Z);R2(Z); U1(X);U1(Y);U2(X);U2(Z);U1(Y)”

Assume last is **U1(Z)** (common typo) or interpret carefully. But likely:
- T1 locks X,Y then does R1(X),W1(Y), locks Z, W1(Z), then unlocks X,Y and later? Or check sequence:
Sequence: L1(X),L1(Y),R1(X),W1(Y),L1(Z), W1(Z), L2(X), W2(X), L2(Z), R2(Z), U1(X),U1(Y),U2(X),U2(Z), U1(Y) — confusing. Or better parse carefully:
“L1(X);L1(Y);R1(X);W1(Y);L1(Z);  (line break) W1(Z);L2(X);W2(X);L2(Z);R2(Z);  U1(X);U1(Y);U2(X);U2(Z);U1(Y)”

A reasonable assumption: after W1(Z), T2 tries L2(X) but T1 still holds X? T1 locked X at start (L1(X)) and unlocked U1(X) only at the end sequence: U1(X) appears at pos11 => so T1 holds X from start until U1(X). T2 does L2(X) at pos7 => **T2 requests lock on X while T1 holds it** ⇒ T2 waits (if X exclusive/context). But in full sequence no deadlock shown (one waits). Also check 2PL: T1 acquires L1(X),L1(Y),L1(Z) in growing phase, then does operations, then unlocks U1(X),U1(Y)… in shrinking phase — but has U1(Y) again at end (odd). But likely **not 2PL in strict form** due to mixed unlocks? Or easier: **deadlock?** probably no cycle in this short trace; **2-PL?** check if any lock acquired after an unlock: T1 unlocks U1(X) at pos11 then later? no other locks acquired, so T1 was growing then shrinking ⇒ follows 2PL pattern? T2 locks X,Z then unlocks ⇒ also 2PL. But with the odd last symbol better state: “Based on the given sequence (verify last unlock), if no transaction requests a lock after releasing one in a cyclic wait, likely no deadlock; check phase order for each transaction.” 

*(Since the exact final symbols are unclear, I’ll give the method):*  
1. **Deadlock?** Build wait-for from lock requests blocked by held locks. If any cycle ⇒ deadlock. From trace: T1 holds X,Y,Z over time? needs checking; likely no cycle ⇒ **no deadlock** (or state assumption).  
2. **2-Phase Locked?** For each Ti, all lock operations (L) before first unlock (U)? If any L after some U ⇒ violates 2PL. Check T1: L1(X),L1(Y),L1(Z) then later U1(X),U1(Y),U1(Y?) ⇒ no L after U ⇒ growing then shrinking ⇒ **2PL** (if sequence correct). T2: L2(X),L2(Z) then U2(X),U2(Z) ⇒ **2PL**.



**Extra explanation:** A transaction that releases a lock and later requests another lock is outside the shrinking phase rules of 2PL. Deadlock analysis is separate: a transaction may follow 2PL and still deadlock, because 2PL does not prevent circular waiting.

---

## UNIT IV

### Q8(a) — 5 Marks
**What is Query Optimization? With a suitable diagram explain different components and their functions in Query Optimization Architecture.**

**Answer:**  
**Query optimization** selects the most efficient execution plan for a query by exploring equivalent relational algebra forms and estimating costs (I/O, CPU) using statistics.

**Components (architecture):**
- **Parser/Translator:** Parses SQL, checks schema, produces initial query tree/RA.
- **Optimizer:** Applies heuristics and cost-based rules, generates alternative plans, estimates cost via **system catalog/statistics**, chooses best plan.
- **Execution engine:** Runs the chosen plan (access methods, join algorithms).
- **Catalog:** Stores metadata (table sizes, indexes, selectivity) used by optimizer.

**Diagram:**
```mermaid
flowchart LR
    Q[SQL] --> P[Parser]
    P --> T[Translator]
    T --> IT[Initial Query Tree]
    IT --> O[Query Optimizer<br/>Heuristics + Cost Model]
    C[(Catalog/Stats)] --> O
    O --> EP[Best Execution Plan]
    EP --> E[Executor]
    E --> R[Result]
```



**Extra explanation:** The optimizer uses the catalog for relation sizes, attribute statistics, and index availability. A heuristic optimizer applies rules quickly; a cost-based optimizer compares estimated costs of several candidate plans.

---

### Q8(b) — 5 Marks
**What is NoSQL Database? With a suitable diagram explain the following types of NoSQL databases: 1. Key-Value Store Database. 2. Graph Databases.**

**Answer:**  
**NoSQL databases** are non-relational systems designed for flexible schemas, horizontal scalability, and high performance on large/distributed data, using models like key-value, document, column-family, or graph (often relaxing strict ACID in favor of BASE in some cases).

1. **Key-Value Store:** Stores data as `(key → value)`. Simple get/put by key; values can be strings, JSON, blobs. Very fast, scalable.  
   *Example:* Redis, DynamoDB (KV). Use: caching, sessions.  
   Diagram (text): `Key1 → Value1`, `Key2 → Value2` in a distributed hash store.

2. **Graph Databases:** Store **nodes** (entities) and **edges** (relationships) with properties. Optimized for traversals and relationship queries.  
   *Example:* Neo4j. Nodes like (User), (Product) with edges (User)-[:BOUGHT]->(Product). Good for social networks, fraud rings.  
   Diagram (text): circles = nodes, arrows = edges labeled by relationship type.


**Extra explanation:** In a key-value store, the value is usually retrieved by exact key lookup and the system does not understand the value's inner structure. In a graph store, relationships are stored explicitly, so path queries such as friends-of-friends are efficient compared with repeated relational joins.
