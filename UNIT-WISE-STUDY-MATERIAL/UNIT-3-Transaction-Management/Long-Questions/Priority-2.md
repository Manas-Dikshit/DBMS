# Unit 3 — Long Questions (Priority 2)

## Q1) Explain deadlock and starvation in transaction processing. (5–6 marks)

### Deadlock
A **deadlock** occurs when two or more transactions are waiting indefinitely for locks held by each other, forming a cycle of dependencies.

**Example:** T1 holds lock on A and requests lock on B; T2 holds lock on B and requests lock on A → neither can proceed.

**Handling (common methods):**
- **Prevention:** Use protocols like Conservative 2PL, or impose lock ordering (request locks in a fixed global order).
- **Detection:** Build a **wait-for graph**; if a cycle exists, deadlock occurred. The DBMS selects a **victim** transaction to abort and rollback to break the cycle.
- **Timeout:** Abort a transaction if it waits too long (simple but may abort non-deadlocked transactions).

### Starvation
**Starvation** occurs when a transaction is repeatedly denied the resources/locks it needs because other transactions are always given priority, so it waits indefinitely (or for a very long time) even though no deadlock exists.

**Example:** A long transaction needing many locks is always preempted in favor of short transactions; or a writer never gets access because readers continuously arrive (in some reader-preference schemes).

**Prevention:** Use **fair scheduling** (FIFO for lock requests), aging, or protocols that ensure bounded waiting.

### Difference (brief)
- Deadlock: circular wait, all involved blocked.
- Starvation: one transaction never gets service due to unfair scheduling/priority, no cycle required.

### Conclusion
Deadlock needs cycle breaking (prevention/detection); starvation needs fair scheduling and bounded waiting.

---


**Extra explanation:** Deadlock and starvation are different. Deadlock means a cycle of blocked transactions; starvation means one transaction waits indefinitely because it is never selected. Deadlock detection uses cycle checks; starvation prevention uses fairness or priority aging.

## Q2) Explain conflict schedules and view serializable schedules. (5–6 marks)

### Conflict schedule / conflict serializability
Two operations **conflict** if they belong to different transactions, access the same data item, and **at least one is a write**. A schedule is **conflict serializable** if it can be transformed into some serial schedule by swapping non-conflicting operations. Equivalently, the precedence graph has **no cycle**.

### View serializable schedule
A schedule is **view serializable** if it is view equivalent to some serial schedule. Key conditions: same initial reads, same read-from relationships, and same final writes on each data item. Every conflict serializable schedule is view serializable; the converse is not always true, and testing view serializability is harder (NP-complete in general). Practical systems typically enforce conflict serializability (e.g., via 2PL).

---


**Extra explanation:** Conflict serializability is easier to test than view serializability, so most practical protocols target it. View equivalence compares initial reads, read-from relationships, and final writes; every conflict serializable schedule is view serializable, but not every view serializable schedule is conflict serializable.

## Q3) Explain different types of schedules with suitable examples. (5–6 marks)

### Definitions
A **schedule** is the chronological order of operations from one or more transactions executed by the DBMS.

### Types
1. **Serial schedule:** Transactions run one after another, no interleaving. Always consistent but low concurrency.  
   Example: `T1` fully, then `T2` fully.

2. **Non-serial schedule:** Operations of transactions are interleaved. Higher concurrency but may cause anomalies if uncontrolled.  
   Example: `R1(A), R2(A), W1(A), W2(A)`.

3. **Serializable schedule:** A non-serial schedule whose effect is equivalent to some serial schedule (conflict or view serializable). This is the correctness target for concurrency control.

4. **Recoverable schedule:** If `Tj` reads a value written by `Ti`, then `Ti` must commit before `Tj` commits. Prevents committing a transaction that read uncommitted (dirty) data from an aborting transaction.

5. **Cascadeless schedule:** If `Tj` reads only values written by transactions that have already committed, cascading aborts are avoided. Every cascadeless schedule is recoverable (under standard assumptions).

6. **Strict schedule:** A transaction does not read or write a data item until the last transaction that wrote it has committed/aborted (stronger form related to strict locking).

### Example (recoverability idea)
If `W1(X)` then `R2(X)` then `C2` then `C1` appears in a bad form? Better: `R2(X)` reads from `T1`, so `C1` must happen before `C2` for recoverability.

### Conclusion
Schedules are classified by interleaving and correctness properties (serializability, recoverability, cascadelessness, strictness); DBMS protocols aim to produce serializable and recoverable (often cascadeless/strict) schedules.

---


**Extra explanation:** In schedule questions, list operations in a single timeline before drawing any graph. Then mark conflicting pairs only when they involve different transactions, the same item, and at least one write. This prevents false edges.

## Q4) What is transaction processing? Explain the lost update problem and temporary or dirty read problem. (5–6 marks)

### Transaction processing
**Transaction processing** is the management of transactions by the DBMS to ensure reliable execution: it uses concurrency control (locking, timestamps, OCC) to allow safe interleaving and recovery mechanisms (logs, checkpoints) to handle failures, while enforcing ACID properties.

### Lost update problem
Occurs when two transactions read the same data item and update it based on the read value without proper synchronization; the second write overwrites the first, losing the first update.  
**Example:** `X = 100`. `T1` reads X (100), computes 100+10, is delayed. `T2` reads X (100), computes 100+20, writes X=120 and commits. `T1` writes X=110 and commits → final is 110, but correct result of both updates could be 130. The +20 update is lost.

### Dirty read (temporary read) problem
Occurs when a transaction reads data written by another transaction that has **not yet committed**. If the writer aborts, the reader has read invalid (“dirty”) data.  
**Example:** `T1` sets `X = 500` (uncommitted). `T2` reads `X = 500` and makes decisions/writes based on it. `T1` aborts and restores `X = 400`. `T2` has used a value that never logically existed → inconsistency.

### Prevention (brief)
Use proper locking (X/S locks), isolation levels, or protocols (2PL) so that writes are not overwritten blindly and uncommitted writes are not read (or are handled by recovery rules).

### Conclusion
Transaction processing coordinates concurrent and failed executions; lost updates come from lost writes due to interleaving, and dirty reads come from reading uncommitted changes—both are prevented by concurrency control and appropriate isolation/recovery.

---


**Extra explanation:** Lost update and dirty read are classic isolation failures. Lost update comes from blind overwrites based on stale reads; dirty read comes from using uncommitted writes. Locking and suitable isolation levels prevent both.

## Q5) Explain physical database tuning with suitable examples. (5–6 marks)

### Definition
**Physical database tuning** is the process of improving database performance by changing **physical-level** decisions and parameters without altering the logical schema design (tables/relations semantics), based on workload analysis.

### Common techniques (with examples)
1. **Indexing:** Create/drop/choose indexes to speed lookups. Example: add a B+ tree index on `Emp(DeptID)` for frequent `WHERE DeptID = ...` queries; avoid over-indexing (slows inserts/updates).
2. **Partitioning:** Split large tables/indexes (range/hash/list). Example: partition `Sales` by year to prune scans.
3. **File/storage layout:** Place hot tables/indexes on faster disks, use tablespaces wisely.
4. **Denormalization (physical/performance choice):** Add redundant data or materialized views to reduce joins for read-heavy workloads (careful with update cost). Example: store `DeptName` in `Emp` summary table.
5. **Buffer pool / memory tuning:** Adjust DB cache sizes for better hit ratio.
6. **Query plan hints and statistics:** Update optimizer statistics; use hints cautiously when optimizer chooses poorly.
7. **Clustering:** Store related rows together (e.g., cluster `Enroll` by `CourseID` if queried by course).

### Steps (typical)
Monitor slow queries → identify bottlenecks (full scans, bad joins) → apply changes (index/partition/denorm) → test and measure impact.

### Conclusion
Physical tuning optimizes performance via indexes, partitioning, storage, caching, and controlled denormalization while keeping logical design stable; changes should be data-driven and tested.


**Extra explanation:** Physical tuning should be guided by measured workload. Create indexes for frequent predicates, avoid too many indexes on update-heavy tables, partition very large relations, and refresh optimizer statistics so plans remain accurate.

