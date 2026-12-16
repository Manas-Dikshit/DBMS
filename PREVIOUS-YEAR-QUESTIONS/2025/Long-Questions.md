# December 2025 (SET 1) — Section B: Long Questions

## UNIT I

### Q2(a) — 5 Marks
**What is Information? Explain the following terms related to Database Systems:**
1. Data Redundancy  
2. Data Inconsistency  
3. Data Integrity  
4. Program Data Independence  

**Answer:**

**Introduction:** In database systems, raw facts are useful only after they are organized, related, and interpreted in a proper context. Many weaknesses of traditional file processing come from poor control over stored data, so understanding these terms is essential before studying DBMS design and administration.

**Information:** **Data** are raw, unprocessed facts such as numbers, names, dates, codes, or symbols (for example, `RollNo = 101`, `Name = Riya`, `Marks = 78`). **Information** is data that has been processed, organized, summarized, or placed in context so that it becomes meaningful and useful for decision-making (for example: a student's marks converted into a result or grade). Thus, information adds meaning, relevance, and purpose to raw data.

1. **Data Redundancy:** Data redundancy means the same or very similar data is stored in more than one place. For example, a customer’s address may appear in sales files, billing files, and delivery files. This wastes storage space, increases maintenance effort, and creates a higher chance of mistakes during updates. Redundant copies also make it harder to maintain a single reliable version of the truth.
2. **Data Inconsistency:** Data inconsistency occurs when different copies of the same data do not agree. For example, if a phone number is updated in one file but not in another, different applications may show different values. Inconsistency often appears as a direct result of redundancy combined with uncontrolled updates, and it reduces trust in the database.
3. **Data Integrity:** Data integrity means data is accurate, valid, and consistent according to defined business rules and constraints. Common forms include **entity integrity** (a primary key cannot be null and must uniquely identify a record), **referential integrity** (a foreign key must refer to a valid primary key or be null only when permitted), **domain integrity** (values must belong to valid data types and allowed ranges), and **user-defined constraints** (for example, salary must be greater than or equal to zero or age must be within a valid range).
4. **Program Data Independence:** This is the ability to change data structures or storage details with little or no effect on application programs. **Physical data independence** means changes in physical storage, indexing methods, file organization, or access paths do not require changes to conceptual or external schemas. **Logical data independence** means changes in the conceptual schema, such as adding a new attribute or modifying relationships, have minimal impact on external schemas and applications, although this is generally harder to achieve. The three-schema architecture is designed to support this separation.

**Conclusion:** Information is processed data that supports decisions, while poor data control leads to redundancy and inconsistency. Integrity constraints protect correctness, and program–data independence reduces maintenance effort when the database evolves. Together, these concepts explain why a DBMS is more reliable than traditional file-based data management.

---

### Q2(b) — 5 Marks
**With suitable examples explain the following mapping techniques used in ER/EER to relational schema:**
1. Mapping of 1:1 relation types.  
2. Mapping of n-ary relationship.  
3. Mapping of weak entity type.  
4. Mapping of Subset–Superset (Generalization/Specialization mapping).  

**Answer:**

1. **Mapping of 1:1 relationship:** For relationship R between A and B (1:1):  
   - Add PK of one side as **FK (unique)** in the other side (prefer side with total participation), including relationship attributes there; or  
   - If both total participation, **merge** into one relation; or  
   - Create a separate relation `(PK_A, PK_B, attrs)` with FKs to both (one key chosen as PK depending on participation).  
   *Example:* `DEPT(MgrSSN UNIQUE FK→EMP, ...)` for DEPT manages EMP in a 1:1 role.

2. **Mapping of n-ary relationship:** Create a new relation containing **PKs of all participating entities as FKs** plus relationship attributes. PK is usually the **combination of all these FKs** (unless specified otherwise).  
   *Example (ternary SUPPLY):* `SUPPLY(SuppID, ProjID, PartID, Qty)`, PK `(SuppID,ProjID,PartID)`.

3. **Mapping of weak entity:** Weak entity W identified by owner E via identifying relationship: create `E(PK_E, ...)` and `W(PK_E, PartialKey, attrs...)` where PK of W is `(PK_E, PartialKey)` and `PK_E` is FK to E. The identifying relationship is represented by this FK.  
   *Example:* `DEPENDENT(EmpSSN, DepName, BDate, ...)` PK `(EmpSSN,DepName)`.

4. **Mapping of Subset–Superset (Generalization/Specialization):** Common options:
   - **Subclass tables:** `Super(PK, common)` and `Sub(PK FK→Super, specific...)` for each subclass.  
   - **Single table:** one table with type attribute and nullable subclass attributes (good for disjoint, few subclasses).  
   - **Total disjoint:** sometimes one table per subclass containing all attributes (merged form).  
   *Example:* `EMP(EmpID,Name)`, `ENGINEER(EmpID FK, Degree)`, `MANAGER(EmpID FK, DeptManaged)`.



**Extra explanation:** For a 1:1 relationship, participation decides where the foreign key belongs. For an n-ary relationship, all participating keys usually form the composite key. For a weak entity, the owner key plus partial key forms the key. These three patterns are frequently asked as short numerical or diagram-based problems.

---

### Q3(a) — 5 Marks
**Explain how database systems are better than traditional record-file systems in storing and managing records.**

**Answer:**  
Traditional file systems store data in separate files per application (formats/programs tightly coupled). Problems: **data redundancy**, **data inconsistency**, **difficulty in accessing data** (new queries need new programs), **data isolation**, **integrity issues**, **atomicity problems**, **concurrent access anomalies**, **weak security**, and **program–data dependence**.

**DBMS advantages:** centralized/shared data with reduced redundancy and better consistency; flexible querying (SQL); integrity constraints enforced; authentication/authorization and views; transaction management (ACID) and concurrency control; backup and recovery; data abstraction and **data independence** (three-schema); better administration and standards.  
*Example:* One `Student` table instead of multiple text files updated separately prevents mismatched phone numbers and enforces keys/FKs centrally.



**Extra explanation:** DBMS centralization also improves administration: a DBA can manage users, storage, backups, and performance from one place. In a file system, these tasks are distributed across independent applications and are easy to neglect.

---

### Q3(b) — 5 Marks
**What is data modelling? With suitable example explain different types of Generalization / Specialization data modelling in Extended Entity Relationship Modelling.**

**Answer:**  
**Introduction:** Before building a database, designers need a clear picture of what information must be stored and how the parts are related. Data modelling provides that structured picture and reduces mistakes during implementation.

**Data modelling** is the process of creating abstract representations of data, relationships, and rules at different levels. The **conceptual level** (ER/EER) shows business entities and relationships in an easy-to-understand form. The **logical level** (for example, a relational schema) organizes data into tables or structures without final DBMS storage details. The **physical level** deals with files, indexes, and storage choices for a specific DBMS. Good data modelling improves communication among stakeholders, clarifies requirements, and acts as a guide for implementation and future changes.

**Generalization (bottom-up):** Several entity types that share common attributes and associations are combined into a higher-level superclass.  
*Example:* `CAR(RegNo, Price, MaxSpeed)` and `TRUCK(RegNo, Price, Tonnage)` share `RegNo` and `Price`, so they can be generalized into `VEHICLE(RegNo, Price)`; `CAR` and `TRUCK` keep their specialized attributes.

**Specialization (top-down):** A superclass is divided into subclasses based on distinct roles or properties.  
*Example:* `EMPLOYEE(EmpID, Name, Salary)` can be specialized into `ENGINEER(Degree)`, `MANAGER(DeptManaged)`, and `TECHNICIAN(SkillLevel)`, each with attributes meaningful only to that subgroup.

**Constraints:** **Disjoint (d)** means an entity can belong to at most one subclass, while **Overlapping (o)** means it may belong to more than one. **Total** participation means every superclass entity must belong to some subclass; **Partial** means some superclass entities need not belong to any subclass.

**Union (category):** A category represents a subclass that is the union of two or more different superclasses. A member of the category is associated with one of those superclass kinds in the design.  
*Example:* `OWNER` may be modeled as a union of `PERSON`, `BANK`, and `COMPANY`.

**Conclusion:** Generalization and specialization organize is-a relationships by sharing common features or defining subroles, while union/category handles membership from different superclass types. Correct use of disjoint/overlap and total/partial constraints makes the EER design precise and unambiguous.

---

## UNIT II

### Q4(a) — 6 Marks
**Answer the following:**
1. Convert the given SQL to equivalent Relational Algebra statement (LEFT JOIN with subquery condition as shown).  
2. Convert the following SQL to equivalent Relational Tuple Calculus statement (INNER JOIN with subquery).  
3. Convert the following Relational Algebra to equivalent SQL statement (given A, B and final result expression context).  

**Answer (based on the text provided):**

#### (1) SQL to Relational Algebra
```sql
SELECT e.eno, e.ename, d.dname
FROM Employee e
LEFT JOIN Department d
ON e.eno = d.hod AND d.dno = (SELECT dno FROM Project WHERE pname != 'Project-1');
```
Let `P1 = \pi_{dno}(\sigma_{\text{pname} \neq 'Project-1'}(\text{Project}))` (or the scalar/set form as used in course; if subquery returns single value in practice, note assumption). A standard RA form using left outer join operator:
\( \pi_{\text{e.eno, e.ename, d.dname}}\left(\text{Employee}\; e \mathop{\Leftarrow\!\Join}_{\text{e.eno}=d.\text{hod}\ \land\ d.\text{dno}\in P1} \text{Department}\; d\right) \)  
(If your syllabus expects a specific notation for anti/selection inside join, write: compute `D2 = Department ⋈ (dno in π_{dno}(σ_{pname!='Project-1'}(Project)))` conceptually then left join Employee on `eno=hod`; examiners usually accept the left join form above with the ON condition clarified.)

**Safer exam form (state assumption):** Assume the subquery returns the set of `dno` values for projects not named 'Project-1':  
`Temp = π_{dno}(σ_{pname<>'Project-1'}(Project))`, `Dmatch = Department ⋈_{dno∈Temp} Department` (conceptual) then  
`Result = π_{eno,ename,dname}(Employee ⟕_{eno=hod ∧ Department.dno in Temp} Department)`. (If single-valued guaranteed, use equality to that value.)

#### (2) SQL to Relational Tuple Calculus
```sql
SELECT e.eno, e.ename, d.name
FROM Employee e
INNER JOIN Dependent d ON e.eno = d.eno
AND d.dno = (SELECT dno FROM Department WHERE dname = 'Research-1');
```
Let the subquery give `dno0 = \pi_{dno}(\sigma_{\text{dname}='Research-1'}(\text{Department}))`. TRC:
\( \{ t.\text{eno}, t.\text{ename}, u.\text{name} \mid t \in \text{Employee} \land u \in \text{Dependent} \land t.\text{eno}=u.\text{eno} \land u.\text{dno}=dno0 \} \)  
or with existential form:
\( \{ \langle eeno, ename, dnameDep \rangle \mid \exists e\in\text{Employee}\exists d\in\text{Dependent}\exists dep\in\text{Department}(e.\text{eno}=d.\text{eno}\land d.\text{eno}=e.\text{eno}? )\ldots\} \) — better write clearly:
\( \{ t \mid t \in \text{Employee} \land \exists s \in \text{Dependent}\,(\,s.\text{eno}=t.\text{eno}\land s.\text{dno}=\text{(result of subquery)}\,)\} \) projected to (eno,ename,name). A standard answer:
\( \{ \langle e.\text{eno}, e.\text{ename}, d.\text{name}\rangle \mid e\in\text{Employee}\land d\in\text{Dependent}\land e.\text{eno}=d.\text{eno}\land \exists x\in\text{Department}(x.\text{dname}='Research-1'\land d.\text{dno}=x.\text{dno})\}. \)

#### (3) Relational Algebra to SQL
“Given: A ← π(eno, ename, dname, age)(Employee ⋈ Department); B ← π(dname, pdno, allocation, pname)(Department ⋈ Project); Find the SQL equivalent of the given result expression.” (join predicates/result expression to be read carefully from original; the user text notes this.)  
A reasonable reconstruction (common exam pattern): if result is something like `π_{eno,ename,dname,allocation,pname}(σ_{age<...}? Or join A,B on dname?)` — but since exact final expression is unclear in the message, state: “From A and B (joins Employee–Department on their common key/condition implied, Department–Project implied), the final SQL is formed by joining A and B on the common attribute `dname` (and selecting required columns).”  
**Recommendation:** In your answer sheet, write the RA given, infer join keys (`Employee.dno = Department.dno`, `Department.dno = Project.pdno`), then write:
```sql
SELECT A.eno, A.ename, A.dname, B.allocation, B.pname
FROM (Employee JOIN Department ON Employee.dno = Department.dno) A
JOIN (Department JOIN Project ON Department.dno = Project.pdno) B
ON A.dname = B.dname;
```
(Adjust ON clause to match the exact RA result expression if you have the original scan.)



**Extra explanation:** When converting SQL to relational algebra or calculus, first name each table and rename attributes if the same names appear in multiple relations. This avoids ambiguity in join and selection predicates and is considered good examination practice.

---

### Q4(b) — 4 Marks
**Explain the following Relational Algebra operators:**
1. Projection Operators.  
2. Semi Join Operators.  
3. Left Join Operator.  
4. Group-By Operators.  

**Answer:**

1. **Projection (π):** Selects specified columns from a relation and removes duplicate tuples. Example: \( \pi_{\text{Name,Dept}}(\text{EMP}) \). **Generalized projection** allows expressions: \( \pi_{\text{ID, Salary*12}}(\text{EMP}) \).
2. **Semi Join (⋉):** \( R \ltimes_\theta S \) returns tuples of R that have **at least one** match in S under condition θ; result attributes are only from R. Useful in distributed queries. Example: students who have taken some course.
3. **Left Outer Join (⟕):** \( R \mathop{\Leftarrow\!\Join}_\theta S \) returns all tuples of R plus matched tuples of S; where no match, S attributes are **NULL**. Example: all employees and their department (NULL if none).
4. **Group-By / Aggregation (𝒢):** Groups tuples by grouping attributes and applies aggregate functions (SUM, AVG, COUNT, MIN, MAX). Example: \( {}_{\text{Dept}}\mathcal{G}_{\text{COUNT(Eid)},\text{AVG(Salary)}}(\text{EMP}) \) gives count and average salary per department.



**Extra explanation:** Group-by is especially important because it changes the level of detail: raw tuples become groups, each described by grouping attributes and aggregate values. In SQL this is written with `GROUP BY`; in relational algebra it is usually represented by the aggregation operator.

---

### Q5(a) — 5 Marks
**What is Multivalued Dependency and how is it different from Functional Dependency? With suitable example explain 4-NF and 5-NF.**

**Answer:**  
**Functional Dependency (FD),** `X → Y`: same X values imply same Y values in the relation.

**Multivalued Dependency (MVD),** `X ↠ Y`: for a fixed X, the set of Y values is independent of the set of other attributes not in X∪Y. Informally, Y and the rest (except X) form independent multivalued facts.

**Differences (key points):** FD gives a single determined value set contextually; MVD gives independent sets (multi-values). FD leads to 2NF/3NF/BCNF issues; MVD leads to **4NF** issues. Notation differs (→ vs ↠).

**4NF:** Relation is in BCNF and has **no non-trivial MVD** `X ↠ Y` where X is not a superkey.  
*Example:* `EmpSkillProject(EmpID, Skill, Project)` with `EmpID ↠ Skill`, `EmpID ↠ Project` independent ⇒ decompose into `EmpSkill(EmpID,Skill)` and `EmpProject(EmpID,Project)`.

**5NF (PJNF):** Relation is in 4NF and cannot be losslessly decomposed into smaller relations by joins except those implied by candidate keys (no non-trivial join dependency).  
*Example (classic):** `Agent_Company_Product` may be joinable from three binary relations without loss in some cases ⇒ decompose into three relations if such join dependency exists.



**Extra explanation:** 4NF decomposition is based on independence, not on a single-value rule. If two multivalued facts are stored in one table, their Cartesian product causes repeated pairs. Splitting the facts into separate tables removes that repetition while preserving the information.

---

### Q5(b) — 5 Marks
**What is a Functional Dependency? Find the minimal set of FDs / Minimum Cover for:** \( F=\{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow AC,\ D\rightarrow E\} \)

**Answer:**  
A **functional dependency** `X → Y` holds if for any two tuples with the same X values, the Y values are the same. It is used to identify keys and for normalization.

**Find minimal cover of** \( F=\{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow AC,\ D\rightarrow E\} \).

**Step 1: RHS to single attributes.**  
`A→B` ok. `AB→C` ok. `D→AC` becomes `D→A, D→C`. `D→E` ok.  
So set: \( \{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow A,\ D\rightarrow C,\ D\rightarrow E\} \).

**Step 2: LHS reduction (extraneous attributes).**  
Check `AB→C`: compute closure of A under current F without changing this FD first: \( A^+ = \{A,B\} \) (using A→B). No C, so B not extraneous from A-side alone? Check removing B: is C in \( A^+ \)? No. Try removing A? is C in \( B^+ = \{B\} \)? No. So `AB→C` cannot be reduced.  
Others: single-attribute LHS, nothing to remove.

**Step 3: Remove redundant FDs.**  
- Check `A→B`: remove it, closure of A under \( \{AB\rightarrow C,\ D\rightarrow A,\ D\rightarrow C,\ D\rightarrow E\} \) is \( \{A\} \)—cannot get B. **Keep.**  
- Check `AB→C`: remove it, use others: \( (AB)^+ \): start {A,B}; A→B gives {A,B}; D→A gives no (no D). No C from others? `D→C` needs D. So no. **Keep.** (Note: C can also come via D→A? no, gives A not C; D→C gives C if D known.) But from AB alone not derivable. **Keep.**  
- Check `D→A`: remove it, \( D^+ \) under \( \{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow C,\ D\rightarrow E\} \): {D}; no A→ gives A? no. So cannot get A. **Keep.**  
- Check `D→C`: remove it, \( D^+ \): {D}→ gives A? `D→A` gives {D,A}; then A→B gives {D,A,B}; then AB→C gives {D,A,B,C} so C is obtained. **Redundant.** Remove `D→C`.  
- Check `D→E`: remove it, \( D^+ \) under remaining \( \{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow A\} \): {D,A,B,C} — no E. **Keep.**

**Resulting set:** \( \{A\rightarrow B,\ AB\rightarrow C,\ D\rightarrow A,\ D\rightarrow E\} \).

Optionally verify quickly: all single RHS, no extraneous LHS, no redundant FDs. **Minimal cover = {A→B, AB→C, D→A, D→E}.**



**Extra explanation:** Always state the definition before calculation: `X→Y` means tuples agreeing on X must agree on Y. Then show the three minimal-cover stages clearly, because marks are often awarded for the procedure even if one closure step has a minor slip.

---

## UNIT III

### Q6(a) — 5 Marks
**Write and explain the properties of a transaction in detail. What are the states of a transaction? Explain with a state transition diagram.**

**Answer:**  
A **transaction** is a logical unit of work that must be executed reliably.

**ACID properties:**
- **Atomicity:** All operations of the transaction happen, or none do (rollback on failure).
- **Consistency:** Transaction moves the database from one valid state to another, preserving all integrity constraints.
- **Isolation:** Concurrent transactions do not interfere improperly; intermediate states are not visible as per isolation level (appears serial in effect).
- **Durability:** Once committed, changes persist even after system crashes (via logs/recovery).

**Transaction states:** Active, Partially Committed, Committed, Failed, Aborted.

**State transition diagram (Mermaid):**
```mermaid
stateDiagram-v2
    direction LR
    [*] --> Active
    Active --> PartiallyCommitted: Last statement executed
    Active --> Failed: Error detected
    PartiallyCommitted --> Committed: Commit successful
    PartiallyCommitted --> Failed: Commit cannot complete
    Failed --> Aborted: Rollback completed
    Aborted --> [*]
    Committed --> [*]
```

**Explanation:** Active while executing; reaches Partially Committed after final operation (changes may be buffered); becomes Committed after durable write; on error goes to Failed then Aborted (undo). Aborted may lead to restart or termination.



**Extra explanation:** Atomicity and durability are mainly supported by recovery management, while isolation is mainly supported by concurrency control. Consistency depends on both correct application logic and enforced database constraints.

---

### Q6(b) — 5 Marks
**What is Shared/Exclusive locking and how is it better than binary locking? Explain with an example of Strict, Conservative and Rigorous 2-PL protocol.**

**Answer:**  
**Locks:**  
- **Shared (S) lock:** Allows read; multiple transactions can hold S on the same item concurrently.  
- **Exclusive (X) lock:** Allows read/write; only one transaction may hold X (and no S) on the item.

**Better than binary locking:** Binary locking allows only one mode (lock/unlock) so any access is exclusive in effect—this **reduces concurrency** (readers block readers). S/X allows **multiple readers** or one writer, improving throughput while preserving correctness.

**Example idea:** Item X: T1 reads (needs S), T2 reads (can also get S) → concurrent reads allowed under S/X, but under binary both would conflict unnecessarily.

**2PL variants:**
- **Strict 2PL:** 2PL phases + **hold all exclusive (X) locks until commit/abort** (often stated as no X released before end). Prevents cascading aborts; improves recoverability.
- **Conservative 2PL (Static):** Transaction **locks all items it will need before starting** (or acquires all at start). If any unavailable, waits before execution begins. **Deadlock-free** in typical form but needs prior knowledge and lowers concurrency.
- **Rigorous 2PL:** 2PL phases + **hold all locks (S and X) until commit/abort**. Strongest common form; easy recovery, no cascading aborts, but lowest concurrency among these.

**Conclusion:** S/X increases concurrency over binary; strict/conservative/rigorous 2PL trade concurrency for recoverability and/or deadlock freedom.



**Extra explanation:** Binary locking treats every access as exclusive, so two readers cannot proceed together. Shared/exclusive locking allows concurrent readers while preserving one-writer-at-a-time safety, which is why it gives better concurrency than binary locking.

---

### Q7(a) — 5 Marks
**What are serial and non-serial schedules? Consider transactions T1,T2,T3 and schedules S1,S2 (as given). Draw precedence graph of S1 and S2 and check conflict serializability.**

**Answer:**  
**Serial schedule:** Transactions execute one after another with no interleaving (e.g., T1 then T2 then T3). Always correct.

**Non-serial schedule:** Operations of different transactions interleaved. Can be efficient but may be incorrect unless serializable.

From the user text (operations listed):
- T1: r1(x); r1(z); w1(z)
- T2: r2(y); r2(z); w2(z)
- T3: r3(y); r3(z); w3(y)

**S1:** r1(x); r3(y); r3(x); r2(y); r2(z); w3(y); w3(z); r1(z); w1(x); w1(z)  
**S2:** r1(x); r3(y); r2(y); r3(x); r1(z); r2(z); w3(y); w3(z); w1(x); w2(z); w1(z)

(We derive conflicts by scanning order; if any symbol unclear, note assumption—but text is readable.)




**Extra explanation:** Serializability is the correctness target, but recoverability is also needed: if a transaction reads uncommitted data, commit order must not cause incorrect rollback. Strict and rigorous protocols are popular because they simplify these recovery rules.
### Analyze S1 order:
1. r1(x)
2. r3(y)
3. r3(x)
4. r2(y)
5. r2(z)
6. w3(y)
7. w3(z)
8. r1(z)
9. w1(x)
10. w1(z)

**Conflicts (different Tx, same item, ≥1 write):**
- x: r1(x)(1) vs r3(x)(3)? read-read no conflict. r1(x)(1) vs w1(x)(9)? same Tx ignore. r3(x)(3): no later write by others on x shown except none (w1(x) is write by T1 after). So conflicts on x: r1(x) before w1(x) → **T1 → T1** none; r3(x)(3) and w1(x)(9): T3 reads x, T1 writes x later → **T3 → T1**.
- y: r3(y)(2), r2(y)(4) read-read. w3(y)(6): conflicts with r2(y)? r2(y) is at 4 (before 6) and T2 read y, T3 wrote y at 6 → **T2 → T3**. r3(y) at 2 before w3(y)(6): T3 read then wrote (same Tx) ignore.
- z: r2(z)(5), w3(z)(7): T2 read z, T3 wrote z → **T2 → T3**. r1(z)(8): after w3(z)(7)? T3 wrote z at 7, T1 read z at 8 → **T3 → T1**. w1(z)(10): after w3(z)(7) → T3 wrote, T1 wrote later → **T3 → T1**. Also r2(z)(5) before w1(z)(10): T2 read, T1 wrote → **T2 → T1**.

So edges found: **T3→T1**, **T2→T3**, **T2→T1**. Graph: T2→T3→T1 and T2→T1. **No cycle.**  
**S1 is conflict serializable** (equivalent to serial order T2, T3, T1 in effect of these conflicts? check: T2 before T3, T3 before T1 ⇒ T2→T1 also implied; order T2,T3,T1 satisfies all.)

### Analyze S2 order:
1. r1(x)
2. r3(y)
3. r2(y)
4. r3(x)
5. r1(z)
6. r2(z)
7. w3(y)
8. w3(z)
9. w1(x)
10. w2(z)
11. w1(z)

**Conflicts:**
- x: r1(x)(1), r3(x)(4): read-read. w1(x)(9): T1 writes x at 9; no prior writes by others on x before 9 except reads—conflicts: r3(x)(4) read by T3, w1(x)(9) written by T1 later → **T3 → T1**.
- y: r3(y)(2), r2(y)(3): read-read. w3(y)(7): T2 read y at 3, T3 wrote y at 7 → **T2 → T3**.
- z: r1(z)(5), r2(z)(6): read-read. w3(z)(8): T1 read z(5), T3 wrote z(8) → **T3→T1**? wait: conflict between r1(z) (T1, op5) and w3(z) (T3, op8): different Tx, same item z, one write → T1 did read at 5, T3 wrote at 8 ⇒ **T1 → T3**. Also r2(z)(6) and w3(z)(8): T2 read, T3 wrote ⇒ **T2 → T3**. w2(z)(10): T3 wrote z at 8, T2 wrote z at 10 ⇒ **T3 → T2**. w1(z)(11): T3 wrote z at 8, T1 wrote z at 11 ⇒ **T3 → T1**. Also check r1(z)(5) vs w2(z)(10): T1 read, T2 wrote ⇒ **T1 → T2**. r2(z)(6) vs w1(z)(11): T2 read, T1 wrote ⇒ **T2 → T1**.

Key edges: from z we get **T1→T3**, **T2→T3**, **T3→T2** (from w3 vs w2), **T3→T1**, **T1→T2**, **T2→T1**. Notice **T3→T2** and **T2→T3**? gives a cycle T2 ↔ T3. Also T1↔T2? from T1→T2 and T2→T1 yes cycle T1↔T2.

Thus precedence graph has cycles (e.g., T2 → T3 → T2). **S2 is not conflict serializable.**

**Final:** S1: acyclic ⇒ conflict serializable. S2: cyclic ⇒ not conflict serializable.

---

## UNIT IV

### Q8(a) — 5 Marks
**Step-by-step optimize the following SQL based on Heuristic Query Optimization Technique:**
```sql
SELECT person_name
FROM works, lives, locates_in
WHERE works.person_name = lives.person_name
AND works.company_name = locates_in.company_name
AND locates_in.city = lives.city;
```
Schema: `works(personname,companyname,salary); lives(personname,street,city); locates_in(companyname,city);`

**Answer:**
Original (conceptual RA): \( \pi_{\text{person\_name}}(\sigma_{\text{w.personname=l.personname}\land\text{w.companyname=li.companyname}\land\text{li.city=l.city}}(\text{works }w \times \text{ lives }l \times \text{ locates\_in }li)) \)

**Heuristic steps:**
1. **Break AND into cascaded selections / push selections down early.** Conditions: join on names/company and `li.city = l.city`. No selection filter given except joins, but we can still push joins early? Or do selections first if any. Here only join conditions.
2. **Apply joins stepwise (avoid large Cartesian products):** join `works` with `lives` on `personname`, then join result with `locates_in` on `companyname` and `city`.
3. **Push projection early:** project needed attributes early to reduce width: from works need `personname,companyname`; from lives need `personname,city`; from locates_in need `companyname,city`.

**Optimized steps (tree-like description):**
- \( T1 = \pi_{\text{personname,companyname}}(\text{works}) \)
- \( T2 = \pi_{\text{personname,city}}(\text{lives}) \)
- \( T3 = \pi_{\text{companyname,city}}(\text{locates\_in}) \)
- \( T4 = T1 \bowtie_{\text{personname}} T2 \) (gives personname,companyname,city)
- \( T5 = T4 \bowtie_{\text{companyname,city}} T3 \) (matches company location city with person city)
- Final: \( \pi_{\text{personname}}(T5) \)

**Final optimized RA (concise):**
\( \pi_{\text{w.personname}}\left((\pi_{\text{personname,companyname}}(\text{works}) \bowtie_{\text{personname}} \pi_{\text{personname,city}}(\text{lives})) \bowtie_{\text{companyname,city}} \pi_{\text{companyname,city}}(\text{locates\_in})\right) \)

This applies heuristic rules: early projection, doing joins after reducing attributes (and conceptually forming smaller intermediate results).



**Extra explanation:** Heuristic optimization does not guarantee the globally cheapest plan, but it is fast and often effective. Cost-based optimization can compare alternatives more carefully using selectivity estimates and index information.

---

### Q8(b) — 5 Marks
**What is Big Data and how is it different from Relational Database? Explain the five Vs used in Big Data.**

**Answer:**  
**Big Data** refers to very large, complex, and fast-changing datasets that traditional data processing/relational systems struggle to handle efficiently, requiring distributed and scalable technologies.

**Differences from Relational Databases (typical):**
| Big Data systems (often NoSQL/Hadoop ecosystem) | Relational Databases |
|---|---|
| Handle massive scale (TB–PB), distributed | Typically smaller scale per node, scale-up common historically |
| Schema-flexible or schema-on-read | Fixed schema, schema-on-write |
| Optimized for variety and velocity | Optimized for structured data and ACID transactions |
| Often eventual consistency (BASE) in some cases | Strong ACID (traditional RDBMS) |
| Horizontal scaling | Vertical scaling more common |

**Five Vs:**
1. **Volume:** Huge amount of data (terabytes to petabytes).
2. **Velocity:** Speed of data generation and processing (real-time/near real-time streams).
3. **Variety:** Different data types/formats (structured, semi-structured JSON/XML, unstructured text/images/video).
4. **Veracity:** Trustworthiness/quality of data (noise, inconsistency, uncertainty).
5. **Value:** Usefulness of data for decision-making/business value (insights gained).

**Conclusion:** Big Data systems address scale, speed, and variety beyond traditional RDBMS, characterized by the 5Vs.



**Extra explanation:** Relational systems remain preferable when strong transactions, complex joins, and mature SQL tooling are required. Big Data platforms are chosen when data volume, variety, and speed dominate the design requirements.

---

### Q9(a) — 5 Marks
**What is a Query Tree? With a suitable diagram explain different steps involved in heuristic query optimization.**

**Answer:**  
A **query tree** (operator tree) is a tree representation of a relational algebra expression: **leaf nodes** are base relations, **internal nodes** are operations (σ, π, ⋈, etc.), and the **root** produces the final result.

**Steps in heuristic query optimization (typical):**
1. **Parse and translate SQL** into an initial relational algebra expression/query tree.
2. **Apply heuristic rules** to transform the tree into a more efficient logical tree:
   - Perform **selection (σ) early** (push down) to reduce rows.
   - Perform **projection (π) early** to reduce columns.
   - Combine cascaded σ/π when possible.
   - Avoid unnecessary Cartesian products; prefer joins with conditions.
   - Reorder joins to reduce intermediate sizes (when safe).
3. **Generate execution plan** choices (logical → physical: join methods, access paths) — often combined with cost estimates in practice, but heuristic step focuses on rules.
4. **Select a plan** (heuristically improved tree) for execution.

**Diagram (flow):**
```mermaid
flowchart LR
    A[SQL Query] --> B[Parser/Translator]
    B --> C[Initial Query Tree]
    C --> D[Apply Heuristics<br/>push σ, push π, reorder joins]
    D --> E[Optimized Query Tree]
    E --> F[Execution Plan]
```

**Example sketch:** Push `σ_{city='X'}` below join so fewer tuples enter the join.



**Extra explanation:** In a query tree, leaves are stored relations and internal nodes are algebraic operators. Heuristics rewrite this tree by moving selections and projections downward; the root still returns exactly the same result as the original tree.

---

### Q9(b) — 5 Marks
**How is the NoSQL database different from relational databases? With suitable examples explain document database and graph database.**

**Answer:**  
**Differences (NoSQL vs Relational):**
- **Schema:** NoSQL often schema-flexible/dynamic; relational uses fixed schema (tables).
- **Scalability:** NoSQL designed for horizontal scaling (sharding) across clusters; relational traditionally scaled vertically (plus some sharding extensions).
- **Data model:** NoSQL uses key-value, document, column-family, graph models; relational uses tables/relations with SQL.
- **Transactions/consistency:** Relational emphasizes ACID; many NoSQL systems favor BASE/eventual consistency for availability/scale (varies by system).
- **Joins:** Relational supports joins naturally; NoSQL often avoids joins or handles them in application/design.

**Document database:** Stores data as **documents** (JSON/BSON/XML-like), each document can have nested fields and flexible structure. Queries by document fields/indexes.  
*Example:* MongoDB. A `users` collection document: `{ "_id":1, "name":"A", "skills":["DBMS","ML"], "address":{"city":"X"}}`.

**Graph database:** Stores **nodes** (entities), **edges** (relationships), and properties on both; optimized for traversals and relationship queries.  
*Example:* Neo4j (Cypher). Nodes: `(Person)`, `(City)`, edge `(Person)-[:LIVES_IN]->(City)`. Good for social networks, recommendations, fraud detection paths.



**Extra explanation:** Document databases are convenient when records have nested or changing fields, while graph databases are convenient when the relationships themselves are as important as the objects. Choosing the wrong model can turn simple relationship queries into expensive joins.
