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

**Prevention:** Use **fair scheduling** (FIFO for lock requests), aging, or protocols that ensure bounded waiting (e.g., wound-wait/wait-die in some systems, or giving priority after waiting time).

### Difference (brief)
- Deadlock: circular wait, all involved blocked.
- Starvation: one transaction never gets service due to unfair scheduling/priority, no cycle required.

### Conclusion
Deadlock is a circular waiting problem solved by prevention/detection and victim selection; starvation is unfair indefinite delay solved by fair policies and bounded waiting mechanisms.

---

## Q2) Explain conflict schedules and view serializable schedules. (5–6 marks)

### Conflict schedule / conflict serializability
Two operations **conflict** if they belong to different transactions, access the same data item, and **at least one is a write**.

A schedule `S` is **conflict serializable** if it can be transformed into some **serial schedule** by swapping **non-conflicting** operations. Equivalently, the **precedence graph** of `S` has **no cycle**.

**Precedence graph:** Nodes = transactions; edge `Ti → Tj` if some operation of `Ti` conflicts with a later operation of `Tj` and `Ti` comes before `Tj` in that conflict order.

### View serializable schedule
A schedule is **view serializable** if it is **view equivalent** to some serial schedule.

**View equivalence conditions** (for same transactions and same reads/writes on same data items, in effect):
1. **Initial read:** If `Tj` reads the initial value of `X` in `S`, it must read the initial value of `X` in the serial schedule.
2. **Read-from:** If `Tj` reads `X` written by `Ti` in `S`, the same must happen in the serial schedule.
3. **Final write:** The transaction that performs the final write on `X` in `S` must perform the final write on `X` in the serial schedule.

**Notes:**
- Every conflict serializable schedule is view serializable.
- Some view serializable schedules are **not** conflict serializable (they may involve “blind writes” cases).
- Testing view serializability is **NP-complete** in general; practical systems usually use conflict serializability (via protocols like 2PL).

### Conclusion
Conflict serializability is checked easily via precedence graphs and enforced by locking protocols; view serializability is broader but harder to test, so DBMSs typically rely on conflict serializability.