# Unit 3 — Long Questions (Priority 2)

## Q1) Explain deadlock and starvation in transaction processing. (5–6 marks)

### Introduction
In locking-based concurrency control, transactions may wait for resources held by others. Two undesirable situations are **deadlock** (a circular wait among transactions) and **starvation** (one transaction waits indefinitely because it is never selected). They are related to scheduling and resource allocation but require different handling strategies.

### Deadlock
A **deadlock** occurs when two or more transactions are waiting indefinitely for locks held by each other, forming a cycle of dependencies. No transaction in the cycle can proceed without the release of a lock held by another in the same cycle.

**Example:** T1 holds a lock on data item A and requests a lock on B. T2 holds a lock on B and requests a lock on A. Each waits for the other → neither can proceed and both remain blocked unless the system intervenes.

**Handling (common methods):**
- **Prevention:** Use protocols that prevent cycles. Examples: **Conservative (static) 2PL** (acquire all locks before execution, so a transaction never waits while holding some locks in a way that creates cycles), or impose a **global lock ordering** (request locks in a fixed order, e.g., always lock A before B).
- **Detection:** Build a **wait-for graph** where nodes are transactions and an edge \( T_i \rightarrow T_j \) means T_i is waiting for a lock held by T_j. If a **cycle** exists, a deadlock has occurred. The DBMS selects a **victim** transaction (based on cost, age, or number of locks held) and aborts/rolls it back to break the cycle, releasing its locks.
- **Timeout:** Abort a transaction if it waits too long. This is simple to implement but may abort non-deadlocked transactions (false positives) and can be slow to detect real deadlocks.

### Starvation
**Starvation** occurs when a transaction is repeatedly denied the resources/locks it needs because other transactions are always given priority, so it waits indefinitely (or for a very long time) even though **no deadlock** exists. The system as a whole may be making progress, but one transaction is unfairly neglected.

**Example:** A long transaction needing many locks is always preempted in favor of short transactions. Or in a reader-preference scheme, writers never get access because readers continuously arrive. Or a transaction at the back of a queue is never served if the scheduler always picks the newest request.

**Prevention:** Use **fair scheduling** (e.g., FIFO for lock requests), **aging** (increase priority of a transaction the longer it waits), or protocols that guarantee **bounded waiting** (a waiting transaction is granted the lock after at most some bounded number of other requests).

### Difference

| Aspect | Deadlock | Starvation |
|---|---|---|
| Cause | Circular wait among transactions | Unfair scheduling/priority, no cycle |
| All involved blocked? | Yes, the cycle is stuck | No, others may proceed; only some wait forever |
| Detection | Wait-for graph cycle | Harder to detect; needs monitoring of wait times |
| Fix | Abort a victim to break cycle | Fair ordering, aging, bounded waiting |

### Conclusion
Deadlock needs cycle breaking through prevention, detection, or timeouts; starvation needs fair scheduling and bounded waiting. Practical systems often combine approaches: use a locking protocol that reduces deadlocks, run a detection algorithm periodically, and apply aging to prevent starvation of long-waiting transactions.

**Extra explanation:** Deadlock and starvation are different. Deadlock means a cycle of blocked transactions; starvation means one transaction waits indefinitely because it is never selected. Deadlock detection uses cycle checks in a wait-for graph; starvation prevention uses fairness or priority aging. In exam answers, give one clear example of each and name the corresponding remedy.

---

## Q2) Explain conflict schedules and view serializable schedules. (5–6 marks)

### Introduction
A non-serial schedule interleaves transactions to improve concurrency, but it must behave like some serial schedule to be correct. Two common notions of equivalence are **conflict equivalence** (leading to conflict serializability) and **view equivalence** (leading to view serializability). Most DBMS concurrency control protocols enforce conflict serializability because it is easier to test.

### Conflict schedule / conflict serializability
Two operations **conflict** if they belong to different transactions, access the same data item, and **at least one is a write**. Non-conflicting operations can be swapped without changing the result.

A schedule is **conflict serializable** if it can be transformed into some serial schedule by swapping non-conflicting operations. Equivalently, the **precedence graph** (nodes = transactions, edge \( T_i \rightarrow T_j \) if a conflicting operation of T_i comes before T_j on the same item) has **no cycle**. A topological order of the graph gives an equivalent serial schedule.

Example: if T1 reads X then T2 writes X, there is a conflict edge T1→T2; all such edges together determine the possible serial orderings.

### View serializable schedule
A schedule is **view serializable** if it is **view equivalent** to some serial schedule. Two schedules are view equivalent if:
1. They have the same **initial reads**: every transaction reads the same initial values of data items.
2. They have the same **read-from relationships**: if transaction Tj reads a value written by Ti in one schedule, it reads the value written by the same Ti in the other.
3. They have the same **final writes**: the last write on each data item is performed by the same transaction in both schedules.

View serializability is a broader notion: **every conflict serializable schedule is view serializable**, but the **converse is not always true**. There exist schedules that are view serializable but not conflict serializable (usually involving "blind writes" that are later ignored). Testing view serializability is **NP-complete** in general, so practical systems do not use it directly; they enforce conflict serializability through locking (2PL) or other protocols.

### Comparison

| Aspect | Conflict serializability | View serializability |
|---|---|---|
| Based on | Swapping non-conflicting operations; precedence graph | Initial reads, read-from, final writes |
| Tests | Efficient (cycle detection in graph) | NP-complete in general |
| Relation | Subset of view serializable | Superset of conflict serializable |
| Used in practice | Yes (2PL, timestamp ordering) | Mainly theoretical |

### Conclusion
Conflict serializability is easier to test and is the practical target of concurrency control; view serializability is a weaker (more permissive) equivalence but computationally expensive to verify. Understanding the distinction helps explain why systems rely on conflict-based protocols.

**Extra explanation:** Conflict serializability is easier to test than view serializability, so most practical protocols target it. View equivalence compares initial reads, read-from relationships, and final writes; every conflict serializable schedule is view serializable, but not every view serializable schedule is conflict serializable. Mention the "blind write" example briefly if space allows: a write that is overwritten before any transaction reads it may create view-equivalent but not conflict-equivalent schedules.

---

## Q3) Explain different types of schedules with suitable examples. (5–6 marks)

### Definitions
A **schedule** is the chronological order of operations from one or more transactions executed by the DBMS. Classifying schedules helps determine whether concurrency is safe and whether recovery is easy.

### Types

1. **Serial schedule:** Transactions run one after another with no interleaving. Always consistent because there are no concurrent conflicts.
   Example: execute all operations of T1, then all operations of T2.

2. **Non-serial schedule:** Operations of different transactions are interleaved. Improves concurrency and resource utilization but may cause anomalies if uncontrolled.
   Example: `R1(A), R2(A), W1(A), W2(A)` — interleaved reads and writes on A.

3. **Serializable schedule:** A non-serial schedule whose effect is equivalent to some serial schedule. This is the correctness target for concurrency control. Subtypes: **conflict serializable** (testable via precedence graph) and **view serializable** (broader but harder to test).

4. **Recoverable schedule:** If transaction `Tj` reads a data item value written by `Tj`'s predecessor `Ti`, then `Ti` must commit **before** `Tj` commits. This prevents a transaction from committing based on uncommitted (and possibly later aborted) data. Without recoverability, a reader that committed cannot be correctly handled if the writer aborts.
   Example (recoverable): `W1(X); R2(X); C1; C2` — T1 commits before T2 commits, so T2's commit is safe even if something else happens later.

5. **Cascadeless schedule:** If `Tj` reads only values written by transactions that have **already committed**, then no cascading aborts are needed. A **cascading abort** occurs when aborting one transaction forces several others (that read its uncommitted writes) to abort as well. Every cascadeless schedule is recoverable, but not every recoverable schedule is cascadeless.

6. **Strict schedule:** A transaction does not read or write any data item until the last transaction that wrote it has **committed or aborted**. Strict schedules are cascadeless and recoverable, and they are easy to implement with strict 2PL (holding X locks until commit/abort).

### Example (recoverability vs cascadelessness)
Consider: `W1(X); R2(X); W2(Y); R1(Y); C1; C2`.
- `R2(X)` reads from T1 (uncommitted), then T1 commits later — this is recoverable only if T2 commits after T1; in this order T1 commits at C1 and T2 commits at C2, so recoverable.
- But T2 read X from uncommitted T1, so it is **not cascadeless** (if T1 had aborted after T2 read X, T2 would also need to abort).

### Conclusion
Schedules are classified by interleaving and correctness properties (serializability, recoverability, cascadelessness, strictness). DBMS protocols aim to produce serializable and recoverable schedules, and often go further to produce cascadeless or strict schedules to simplify recovery.

**Extra explanation:** In schedule questions, list operations in a single timeline before drawing any graph. Then mark conflicting pairs only when they involve different transactions, the same item, and at least one write. For recoverability, check every read: if Tj reads from Ti, confirm Ti commits before Tj. This stepwise method prevents mistakes and earns full marks.

---

## Q4) What is transaction processing? Explain the lost update problem and temporary or dirty read problem. (5–6 marks)

### Transaction processing
**Transaction processing** is the management of transactions by the DBMS to ensure reliable and correct execution. It combines:
- **Concurrency control** (locking, timestamp ordering, optimistic concurrency control) to allow safe interleaving of operations from multiple transactions.
- **Recovery mechanisms** (write-ahead logging, checkpoints, undo/redo) to handle failures such as crashes, aborts, and system errors.
- Enforcement of **ACID properties** so that each transaction appears atomic, preserves consistency, is isolated from others, and is durable once committed.

The goal is high throughput and concurrency while preventing anomalies and guaranteeing correctness.

### Lost update problem
Occurs when two transactions read the same data item and then update it based on the read value **without proper synchronization**; the second write overwrites the first, so the first update is lost.

**Example:** `X = 100`.
- `T1` reads X (100), computes `100 + 10 = 110`, then is delayed.
- `T2` reads X (100), computes `100 + 20 = 120`, writes X = 120, and commits.
- `T1` resumes, writes X = 110, and commits.

Final value is 110, but the correct result of both updates should be 130. The +20 update made by T2 is lost because T1 overwrote it with its own stale computation.

**Prevention:** Use exclusive locks (X locks) so that once a transaction reads and intends to write, others cannot read or write the same item until it finishes; or use atomic read-modify-write operations; or enforce higher isolation levels.

### Dirty read (temporary read) problem
Occurs when a transaction reads data written by another transaction that has **not yet committed**. If the writing transaction later aborts, the value read was never a valid part of the database state, so the reader used “dirty” data.

**Example:**
- `T1` sets `X = 500` (uncommitted).
- `T2` reads `X = 500` and makes decisions or writes other data based on it.
- `T1` aborts and restores `X = 400`.

Now `T2` has acted on a value (500) that never logically existed, which can lead to incorrect results or inconsistencies.

**Prevention:** Do not allow reading uncommitted data — use strict locking (hold X locks until commit) or set isolation levels such as READ COMMITTED or higher so that only committed values are read.

### Other common anomalies (brief)
- **Non-repeatable read:** A transaction reads the same item twice and gets different values because another transaction committed an update in between.
- **Phantom read:** A transaction re-executes a query and sees new rows inserted by another committed transaction.

### Conclusion
Transaction processing coordinates concurrent and failed executions. Lost updates result from overwriting writes based on stale reads, and dirty reads result from reading uncommitted changes. Both are prevented by proper concurrency control (locking, protocols like 2PL) and appropriate isolation/recovery policies.

**Extra explanation:** Lost update and dirty read are classic isolation failures. Lost update comes from blind overwrites based on stale reads; dirty read comes from using uncommitted writes. Locking and suitable isolation levels (READ COMMITTED prevents dirty reads; REPEATABLE READ / SERIALIZABLE prevent lost updates and non-repeatable reads) are the standard defenses. In answers, show the timeline of operations clearly.

---

## Q5) Explain physical database tuning with suitable examples. (5–6 marks)

### Definition
**Physical database tuning** is the process of improving database performance by changing **physical-level** decisions and parameters without altering the logical schema design (the meaning and relationships of tables). It is driven by workload analysis, measurement, and testing.

### Common techniques (with examples)

1. **Indexing:** Create, drop, or choose appropriate indexes to speed lookups and joins. Example: add a B+ tree index on `Emp(DeptID)` for frequent `WHERE DeptID = ...` queries. Avoid over-indexing because every index slows inserts, updates, and deletes.

2. **Partitioning:** Split large tables or indexes by range, hash, or list so the DBMS can prune irrelevant partitions during queries. Example: partition `Sales` by year so a query for last year's data scans only one partition.

3. **File/storage layout:** Place hot tables and indexes on faster storage (SSDs), spread files across disks/tablespaces to reduce I/O contention, and use appropriate block sizes.

4. **Denormalization (physical/performance choice):** Add redundant data or materialized views to reduce joins for read-heavy workloads. Example: store `DeptName` in an `EmpSummary` table so reports do not join `Emp` and `Dept` repeatedly. This increases update cost and must be managed carefully.

5. **Buffer pool / memory tuning:** Adjust DB cache sizes (buffer pool, sort area, query cache where applicable) to improve hit ratios and reduce disk I/O.

6. **Query plan hints and statistics:** Keep optimizer statistics up to date so the query optimizer chooses good plans. Use hints cautiously only when the optimizer consistently chooses poorly despite accurate statistics.

7. **Clustering:** Store related rows together physically. Example: cluster `Enroll` by `CourseID` if most queries retrieve all enrolments for a course, improving locality and reducing disk reads.

### Typical steps
Monitor slow queries → identify bottlenecks (full table scans, bad joins, high I/O) → apply targeted changes (index, partition, denormalization) → test and measure impact → repeat. Changes should be data-driven and reversible where possible.

### Trade-offs
Every tuning action has costs: indexes speed reads but slow writes; denormalization speeds reads but complicates updates; partitioning helps large scans but adds complexity. The goal is to balance read and write performance for the actual workload.

### Conclusion
Physical tuning optimizes performance via indexes, partitioning, storage, caching, and controlled denormalization while keeping the logical design stable. Changes should be measured, tested, and aligned with real query patterns.

**Extra explanation:** Physical tuning should be guided by measured workload, not guesses. Create indexes for frequent predicates, avoid too many indexes on update-heavy tables, partition very large relations, and refresh optimizer statistics so plans remain accurate. Mention that physical tuning complements, but does not replace, good logical design and query writing.