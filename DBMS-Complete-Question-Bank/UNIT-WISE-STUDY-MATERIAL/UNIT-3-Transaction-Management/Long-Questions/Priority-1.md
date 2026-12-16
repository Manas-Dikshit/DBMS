# Unit 3 — Long Questions (Priority 1)

## Q1) Explain the properties of a transaction (ACID properties) and transaction states with a state transition diagram. (5–8 marks)

### Introduction
A **transaction** is a logical unit of work on a database that must be executed reliably. Database systems guarantee correctness using **ACID properties** and manage execution through defined **transaction states**.

### ACID properties
1. **Atomicity:** Transaction is all-or-nothing. Either all operations are performed or none are (after failure, partial effects are undone).
2. **Consistency:** A transaction takes the database from one valid state to another valid state, preserving all defined rules (constraints, cascades, triggers as specified).
3. **Isolation:** Concurrent transactions should not interfere improperly; each should appear to execute as if alone (depending on isolation level).
4. **Durability:** Once a transaction is committed, its changes survive system crashes (ensured by logging/recovery).

**Example:** Bank transfer debiting Account A and crediting Account B must be atomic; balances must remain consistent; concurrent transfers must be isolated; committed transfer must be durable.

### Transaction states
Common states:
- **Active:** Transaction is executing read/write operations.
- **Partially committed:** Final statement executed; changes may be in memory/buffers, waiting to ensure commit is possible.
- **Committed:** Changes are permanently recorded.
- **Failed:** Normal execution can no longer proceed (error or violation).
- **Aborted:** Transaction rolled back; database restored to state before transaction started (may be restarted or terminated).

### State transition diagram (Mermaid)
```mermaid
stateDiagram-v2
    [*] --> Active
    Active --> PartiallyCommitted: Last operation done
    Active --> Failed: Error occurs
    PartiallyCommitted --> Committed: Write/commit successful
    PartiallyCommitted --> Failed: Commit fails
    Failed --> Aborted: Rollback done
    Aborted --> [*]
    Committed --> [*]
```

### Brief explanation of transitions
- Active → Partially Committed: after the last instruction, system checks feasibility (constraints, logs ready).
- Partially Committed → Committed: commit record written and changes guaranteed by recovery mechanism.
- Active/Partially Committed → Failed: runtime error, constraint violation, deadlock abort, or system failure detected.
- Failed → Aborted: undo all effects (rollback). After abort, the transaction may be restarted (if transient) or ended.

### Conclusion
ACID properties define correctness guarantees for transactions; transaction states and transitions describe the lifecycle from start to commit/abort, supported by concurrency control and recovery subsystems.

---

## Q2) What is Two-Phase Locking Protocol (2PL)? Explain Strict, Conservative and Rigorous 2PL. (5–8 marks)

### Introduction
**Two-Phase Locking (2PL)** is a concurrency control protocol that uses locks to ensure **conflict serializability** of schedules. Transactions must follow rules about when they can acquire and release locks.

### Two-Phase Locking (basic)
A transaction follows 2PL if it has two phases:
- **Growing phase:** Transaction may acquire locks but **may not release** any lock.
- **Shrinking phase:** Transaction may release locks but **may not acquire** any new lock.

Basic 2PL guarantees **conflict serializability** but does **not** guarantee **cascadelessness** and may allow some recovery issues (dirty reads possible in some interpretations unless combined with strict rules) and can cause **deadlocks**.

### Strict 2PL
- Follows 2PL rules.
- **Holds all exclusive (write) locks until commit or abort.**
- Shared locks may be released earlier in some definitions, but commonly in strict 2PL write locks held to end; often stated as: “a transaction releases no locks until it commits or aborts” in a strict form used in practice? (Exam convention varies.) A common exam definition: **Strict 2PL** requires that any data item written by a transaction is locked in exclusive mode and **not released until the transaction commits or aborts**. This helps avoid **cascading aborts**.
- **Advantage:** Cascadeless schedules (generally), easier recovery.

### Conservative 2PL (Static 2PL)
- Transaction **must lock all data items it will ever need before it begins execution** (pre-declaration).
- If it cannot obtain all required locks, it waits without holding some locks in a way that causes issues? Or simply does not start? Standard: acquire all locks at start (growing phase is effectively done at beginning); then execute; then release in shrinking phase.
- **Advantage:** **Deadlock-free** (no cyclical waiting formed because it does not wait while holding partial set in the usual dynamic way? Or more directly, it does not request locks later).  
- **Disadvantage:** Hard to know all items in advance; reduced concurrency; may lock unused items.

### Rigorous 2PL
- Follows 2PL.
- **Holds all locks (both shared and exclusive) until commit or abort.**
- Stronger than strict 2PL.
- **Advantage:** Produces **conflict serializable** and also **strict** schedules in terms of locking; easy recovery; no cascading aborts.
- **Disadvantage:** Lower concurrency (locks held longer).

### Summary table
| Protocol | Lock acquisition | Lock release | Deadlock-free? | Cascadeless help |
|---|---|---|---|---|
| Basic 2PL | Growing then shrinking | After growing phase | No | No guarantee |
| Conservative 2PL | All at beginning | After execution (shrinking) | Yes (generally) | Can help |
| Strict 2PL | 2PL + keep X locks to end | X locks until commit/abort | No | Yes (avoids cascading aborts) |
| Rigorous 2PL | 2PL + keep all locks to end | All until commit/abort | No | Yes (strong) |

### Conclusion
2PL ensures serializability by phase rules; strict/rigorous variants improve recoverability by delaying releases, while conservative 2PL avoids deadlocks by pre-locking at the cost of concurrency.