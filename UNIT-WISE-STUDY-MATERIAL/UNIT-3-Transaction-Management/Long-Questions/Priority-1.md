# Unit 3 — Long Questions (Priority 1)

## Q1) Explain the properties of a transaction (ACID properties) and transaction states with a state transition diagram. (5–8 marks)

### Introduction
A **transaction** is a logical unit of database work that must execute reliably even with errors, crashes, and concurrency. DBMS guarantees correctness through ACID properties and tracks states.

### ACID
- **Atomicity:** All-or-nothing execution. On failure, partial effects are rolled back.
- **Consistency:** A transaction moves a valid database state to another valid state, respecting constraints.
- **Isolation:** Concurrent transactions do not see each other's intermediate effects improperly; the effect is as if executed alone at some isolation level.
- **Durability:** Committed changes survive crashes, supported by logging/recovery.

**Example:** Bank transfer debit/credit must either both occur or neither occur; committed transfer must not disappear after restart.

### Transaction states
**Active** (executing), **Partially committed** (last operation done, awaiting final commit), **Committed** (changes permanent), **Failed** (cannot continue), **Aborted** (rolled back).

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Active
    Active --> PartiallyCommitted: Last operation
    Active --> Failed: Error
    PartiallyCommitted --> Committed: Commit success
    PartiallyCommitted --> Failed: Commit failure
    Failed --> Aborted: Rollback
    Aborted --> [*]
    Committed --> [*]
```

### Conclusion
ACID defines correctness guarantees; transaction states define the lifecycle from start to commit or abort.

**Extra explanation:** ACID properties are often tested with a banking example. Use one transfer operation to explain all four: atomicity prevents half-transfer, consistency preserves balances, isolation hides intermediate states, and durability preserves the committed result after a crash.

---

## Q2) What is Two-Phase Locking Protocol (2PL)? Explain Strict, Conservative and Rigorous 2PL. (5–8 marks)

### 2PL
Two-phase locking requires each transaction to pass through:
1. **Growing phase:** acquire locks, release none.
2. **Shrinking phase:** release locks, acquire none.

Basic 2PL guarantees **conflict serializability** but not deadlock freedom and does not by itself ensure recoverability/cascadelessness.

### Variants
- **Strict 2PL:** Follows 2PL and holds **exclusive locks until commit/abort**, preventing cascading aborts in common textbook form.
- **Conservative (static) 2PL:** Acquires **all required locks before execution begins**. If any cannot be obtained, transaction waits before holding partial locks. Usually deadlock-free but lowers concurrency.
- **Rigorous 2PL:** Holds **all locks (shared and exclusive) until commit/abort**. Strong and easy recovery, but lowest concurrency.

### Conclusion
Basic 2PL ensures serializability; strict/rigorous improve recovery safety; conservative prevents deadlock at the cost of flexibility.

**Extra explanation:** In 2PL answers, always distinguish what is guaranteed and what is not. Basic 2PL guarantees conflict serializability but may deadlock. Strict and rigorous 2PL improve recovery behavior; conservative 2PL reduces deadlock risk but needs advanced knowledge of all accessed items.

---

## Q3) What are serial and non-serial schedules? Explain conflict serializability using a precedence graph. (5–8 marks)

### Serial and non-serial schedules
A **serial schedule** executes transactions completely one after another, with no interleaving. A **non-serial schedule** interleaves operations of multiple transactions to improve concurrency.

### Conflict serializability
Two operations conflict if they are from different transactions, access the same data item, and at least one is a write. A schedule is conflict serializable if it can be transformed into a serial schedule by swapping **non-conflicting** operations.

### Precedence graph
Nodes = transactions. Edge \( Ti \rightarrow Tj \) if a conflicting operation of Ti occurs before a conflicting operation of Tj. The schedule is conflict serializable **iff the graph is acyclic**. A topological order of an acyclic graph gives an equivalent serial schedule.

### Conclusion
Conflict serializability is the practical correctness test used in DBMS concurrency control; cycles in the precedence graph identify nonserializable interleavings.

**Extra explanation:** When drawing a precedence graph, place one node per transaction and add an edge for every conflicting ordered pair. A single cycle is enough to reject conflict serializability. If no cycle exists, a topological order gives an equivalent serial schedule.

---

## Q4) Explain Shared and Exclusive locking. How are they better than binary locking? (5–8 marks)

### Lock modes
- **Shared (S) lock:** for reading. Multiple transactions may hold S on the same item.
- **Exclusive (X) lock:** for writing. Only one transaction may hold X, and no S lock coexists with it.

### Compatibility (S vs X)
| Current / Request | S | X |
|---|---|---|
| S | Yes | No |
| X | No | No |

### Better than binary locking
Binary locking has only locked/unlocked, so all accesses are effectively exclusive. Even two readers conflict unnecessarily. Multiple-mode S/X locking permits **concurrent readers** while ensuring exclusive writing, improving concurrency without sacrificing correctness.

### Conclusion
S/X locking is the standard basis for 2PL and recoverable concurrency control because it balances safety and parallelism.

**Extra explanation:** Shared/exclusive locking is a multiple-mode locking scheme. It is superior to one-mode binary locking because it permits concurrent readers while still ensuring that a writer has exclusive access. Compatibility tables are very effective in exam answers.

---

## Q5) Explain database recovery techniques: Deferred Update, Immediate Update, Shadow Paging. (5–8 marks)

### Deferred Update
Actual database writes are deferred until transaction commit. Uncommitted changes stay in buffers/log. On abort, no database undo is needed because nothing was applied. Redo may still be needed if commit is recorded before all writes reach disk.

### Immediate Update
Updates may be written to the database before commit. Logs record old and new values. On failure/abort, undo is required for uncommitted transactions; redo may be required for committed changes not fully written.

### Shadow Paging
Two page tables are kept: a **shadow** table pointing to old pages and a **current** table pointing to updated copies. On commit, current becomes official; on abort, discard current and keep shadow. It avoids conventional undo for page-level changes but may waste pages.

### Conclusion
Deferred update reduces undo work, immediate update gives earlier disk changes but needs both undo/redo, and shadow paging switches page tables at commit.

**Extra explanation:** For recovery answers, state what is written to disk before failure and whether undo/redo is needed. Deferred update mainly needs redo in some designs, immediate update needs undo and redo, and shadow paging switches page tables at commit.
