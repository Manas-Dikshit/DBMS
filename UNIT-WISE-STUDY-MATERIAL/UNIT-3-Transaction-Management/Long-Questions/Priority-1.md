# Unit 3 — Long Questions (Priority 1)

## Q1) Explain the properties of a transaction (ACID properties) and transaction states with a state transition diagram. (5–8 marks)

### Introduction
A **transaction** is a logical unit of database work that must execute reliably even with errors, crashes, and concurrency. A single transaction may contain several read and write operations, but from the user's perspective it is one indivisible task. The DBMS guarantees correctness through **ACID** properties and tracks the transaction's lifecycle through defined **states**.

### ACID properties

- **Atomicity:** All-or-nothing execution. Either every operation in the transaction is performed, or none of its effects appear in the database after a failure. Partial results are removed by a **rollback** using the log. Example: in a fund transfer, both the debit and the credit must happen, or neither must happen.

- **Consistency:** A transaction moves the database from one **valid state** to another valid state, respecting all integrity constraints (keys, foreign keys, domain checks, user rules). The DBMS does not enforce every business rule automatically, but it guarantees that if the transaction is correct and no other transaction interferes improperly, the final state satisfies constraints. Example: after a transfer, the sum of balances in the affected accounts remains consistent with the rules of the system.

- **Isolation:** Concurrent transactions should not see each other's **intermediate effects** in an uncontrolled way. The final outcome should be the same as if transactions ran one after another at some **isolation level** (read uncommitted, read committed, repeatable read, serializable). Isolation is enforced by locking, timestamps, or multiversion concurrency control. Example: two people booking the last seat should not both succeed through conflicting interleavings.

- **Durability:** Once a transaction commits, its changes must survive subsequent **system crashes**, power failures, or restarts. This is typically achieved by writing commit records and data changes to **stable storage** via logging (write-ahead logging) and recovery procedures. Example: after a successful transfer commit, a server crash must not erase the updated balances.

**Example (bank transfer):** `T` does `R(A); A := A-500; W(A); R(B); B := B+500; W(B); Commit`. Atomicity prevents half-transfer, consistency preserves balance rules, isolation hides intermediate A/B states from other transactions, and durability keeps the committed result after a crash.

### Transaction states
- **Active:** the transaction is executing its operations.
- **Partially committed:** the final operation has been performed, but the commit has not yet been guaranteed as durable (the DBMS is finishing commit processing).
- **Committed:** all changes are permanent in the database.
- **Failed:** the transaction cannot proceed due to an error, constraint violation, deadlock victim selection, or system failure.
- **Aborted:** the transaction has been rolled back (undone) and the database restored to the state before the transaction began; the transaction may be restarted or terminated.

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

### State transitions (brief)
- Active → Partially committed: when the last operation of the transaction is executed.
- Active → Failed: on logical error, deadlock, or system failure detected during execution.
- Partially committed → Committed: if commit processing succeeds (log flushed, changes made durable).
- Partially committed → Failed: if a hardware fault or commit failure occurs before durability is guaranteed.
- Failed → Aborted: after rollback/undo completes.
- After Aborted, the transaction is either restarted (if the system policy allows) or terminated. After Committed, it is finished.

### Conclusion
ACID defines correctness guarantees; transaction states define the lifecycle from start to commit or abort. A robust DBMS enforces ACID through locking/concurrency control, logging, and recovery, and records each transition so it can recover correctly after failures.

**Extra explanation:** ACID properties are often tested with a banking example. Use one transfer operation to explain all four: atomicity prevents half-transfer, consistency preserves balances, isolation hides intermediate states, and durability preserves the committed result after a crash. When drawing the state diagram, label every transition and note that "Failed → Aborted" is followed by either restart or termination.

---

## Q2) What is Two-Phase Locking Protocol (2PL)? Explain Strict, Conservative and Rigorous 2PL. (5–8 marks)

### 2PL (basic)
Two-phase locking requires each transaction to pass through two phases for its lock requests/releases:
1. **Growing phase:** the transaction may acquire locks but must release **none**.
2. **Shrinking phase:** the transaction may release locks but may acquire **no new** locks.

Once a transaction releases its first lock, it enters the shrinking phase and cannot go back to the growing phase. Basic 2PL guarantees **conflict serializability** because it ensures that the schedule's serialization order is related to the points of lock acquisitions. However, basic 2PL does **not** prevent deadlocks, and it does not by itself ensure recoverability or cascadelessness (a transaction may release locks before committing and others may read its uncommitted data).

### Why two phases matter
If a transaction could acquire and release locks arbitrarily, it might create cycles in the precedence graph. The phase rule enforces a consistent locking point (often associated with lock-point analysis), which prevents certain non-serializable interleavings.

### Variants

- **Strict 2PL:** Follows 2PL and holds **all exclusive (X) locks until commit or abort**. Shared locks may follow normal 2PL rules in some definitions, but the key property is that no other transaction can read or write data written by an uncommitted transaction. This prevents **cascading aborts** in common textbook form because committed transactions do not depend on uncommitted ones.

- **Conservative (static) 2PL:** Acquires **all locks required by the transaction before execution begins**. If any lock cannot be obtained, the transaction waits (or is delayed) before holding any partial set. This usually makes the system **deadlock-free** (transactions never hold some locks while waiting for others in a cyclic way under the static rule), but it reduces concurrency because locks are held longer and the transaction must know its full access set in advance.

- **Rigorous 2PL:** Holds **all locks (both shared and exclusive) until commit or abort**. This is stronger than strict 2PL and makes recovery simple: a committed transaction never read from an uncommitted one and no cascading aborts occur. Concurrency is lowest among these variants because locks are released only at the very end.

### Comparison

| Variant | Locks held until | Serializability | Deadlock | Cascading aborts | Concurrency |
|---|---|---|---|---|---|
| Basic 2PL | Phase-based release | Yes (conflict) | Possible | Possible | Moderate |
| Strict 2PL | X locks until commit/abort | Yes | Possible | Prevented (typical) | Better than rigorous |
| Conservative 2PL | All locks before start; held per normal rules after | Yes | Usually avoided | Depends | Lower |
| Rigorous 2PL | All locks until commit/abort | Yes | Possible | Prevented | Lowest |

### Conclusion
Basic 2PL ensures serializability; strict and rigorous improve recovery safety by holding locks until commit/abort; conservative prevents deadlock at the cost of knowing all data items in advance and reduced concurrency. Practical systems often use strict 2PL as a balance.

**Extra explanation:** In 2PL answers, always distinguish what is guaranteed and what is not. Basic 2PL guarantees conflict serializability but may deadlock. Strict and rigorous 2PL improve recovery behavior (especially avoiding cascading aborts); conservative 2PL reduces deadlock risk but needs advanced knowledge of all accessed items and lowers concurrency. Mention that these are **locking-based** concurrency control protocols and compare them in a small table for clarity.

---

## Q3) What are serial and non-serial schedules? Explain conflict serializability using a precedence graph. (5–8 marks)

### Serial and non-serial schedules
A **schedule** is the chronological order of operations from one or more transactions executed by the DBMS (as seen by the database).

A **serial schedule** executes transactions completely one after another, with no interleaving of operations from different transactions. For example, run all of T1, then all of T2. Serial schedules are always considered **correct** for consistency because there are no concurrency conflicts in execution order, but they give **low concurrency** and poor resource utilization.

A **non-serial schedule** allows operations of multiple transactions to be interleaved. This improves concurrency and throughput, especially when transactions wait for I/O, but it can lead to **anomalies** (lost update, dirty read, etc.) unless controlled by concurrency control. A non-serial schedule is called **serializable** if its effect is equivalent to some serial schedule.

### Conflict and conflict serializability
Two operations **conflict** if they are from different transactions, access the same data item, and **at least one is a write**. The three conflicting pairs are: write–write, read–write, write–read on the same item by different transactions. Operations that conflict cannot be swapped without changing the outcome.

A schedule is **conflict serializable** if it can be transformed into some serial schedule by swapping **non-conflicting** operations. This is a practical correctness condition because it can be tested efficiently.

### Precedence graph (serializability graph)
- Nodes = transactions in the schedule.
- Directed edge \( T_i \rightarrow T_j \) if a conflicting operation of \( T_i \) occurs **before** a conflicting operation of \( T_j \) on the same data item.

The schedule is **conflict serializable if and only if the graph is acyclic**. If the graph has a **cycle**, the schedule is not conflict serializable.

**Example:** For operations involving T1,T2 on items A,B, draw edges for each conflicting ordered pair. If the result is T1→T2→T1, there is a cycle and the schedule is not serializable.

### Using the graph
If the precedence graph is acyclic, perform a **topological sort** to obtain an equivalent serial schedule. The topological order preserves all the "must be before" edges from the graph. This serial order is what the non-serial schedule effectively behaved like.

### Conclusion
Conflict serializability is the practical correctness test used in DBMS concurrency control; cycles in the precedence graph identify nonserializable interleavings. It is checked in theory (and enforced in practice by protocols like 2PL), while view serializability is a broader but harder-to-test notion.

**Extra explanation:** When drawing a precedence graph, place one node per transaction and add an edge for every conflicting ordered pair. A single cycle is enough to reject conflict serializability. If no cycle exists, a topological order gives an equivalent serial schedule. Always state which operations conflict and why before drawing edges to earn method marks.

---

## Q4) Explain Shared and Exclusive locking. How are they better than binary locking? (5–8 marks)

### Lock modes
- **Shared (S) lock:** used for **reading**. Multiple transactions may hold an S lock on the same data item at the same time. It allows concurrent reads but blocks any writer.
- **Exclusive (X) lock:** used for **writing** (and sometimes for read-modify-write). Only **one** transaction may hold an X lock on a data item, and **no** S lock can coexist with it while X is held. It gives full control to the holder for that item.

A transaction must request the appropriate lock before accessing the item and follow a locking protocol (such as 2PL) for when locks can be acquired and released.

### Compatibility (S vs X)
| Current / Request | S | X |
|---|---|---|
| S | Yes | No |
| X | No | No |

Meaning: if any transaction holds an X lock, no other S or X request is granted. If one or more hold S locks, a new S request is granted but an X request is denied until all S locks are released.

### Better than binary locking
**Binary locking** has only two states: locked or unlocked. Any access (read or write) typically requires locking the item exclusively, so even two readers conflict unnecessarily. This forces serial-like access for reads and wastes concurrency.

**Multiple-mode (shared/exclusive) locking** permits **concurrent readers** while ensuring exclusive writing. Examples:
- Many users can read a product price at the same time (all hold S locks).
- Only one user can update the price at a time (needs X lock), and no readers are allowed during the write.

This improves throughput and response time without sacrificing correctness, and it is the foundation of 2PL and most practical concurrency control systems.

### Additional notes
- Some systems add modes like **Update (U)** locks to prevent deadlocks between read-then-write transactions, but S/X is the basic model.
- Lock granularity (item, page, table, database) affects concurrency and overhead; finer granularity increases concurrency but increases lock management cost.

### Conclusion
S/X locking is the standard basis for 2PL and recoverable concurrency control because it balances safety and parallelism: readers can proceed together, writers get exclusive access, and conflicts are resolved through the compatibility matrix.

**Extra explanation:** Shared/exclusive locking is a multiple-mode locking scheme. It is superior to one-mode binary locking because it permits concurrent readers while still ensuring that a writer has exclusive access. Compatibility tables are very effective in exam answers. Mention that without X-lock exclusivity, lost updates and dirty reads could occur; without allowing multiple S locks, concurrency would be too low.

---

## Q5) Explain database recovery techniques: Deferred Update, Immediate Update, Shadow Paging. (5–8 marks)

### Introduction
Database recovery restores the database to a consistent state after failures such as transaction errors, system crashes, or media faults. Techniques use **logs** (and sometimes page tables) to decide whether to undo uncommitted work, redo committed work, or switch to an older page version.

### Deferred Update
In the **deferred update** (also called no-undo/redo-in-some-forms) approach, actual database writes are **deferred** until the transaction reaches commit. Uncommitted changes are kept in memory buffers and recorded in the log, but the physical database is not updated until commit is declared (or just before). 
- On **abort/failure** before commit: no **undo** is needed because the database was never changed; the DBMS simply discards the buffered changes.
- On **commit**: the log records the changes and the commit record; if the system crashes after commit but before all modified pages are written to disk, **redo** may be required to reapply the committed changes from the log (in redo-logging variants).
This reduces undo work but may delay durability of updates until commit.

### Immediate Update
In the **immediate update** approach, updates may be written to the database **before** commit (while the transaction is still active), provided the log records are written first (write-ahead logging).
- On **failure/abort**: **undo** is required for all changes made by uncommitted transactions (restore old values from the log).
- After a crash, for transactions that committed but whose changes may not have reached disk, **redo** may be required.
This gives earlier visibility of changes but requires both undo and redo (the common ARIES-style approach is based on this idea). Checkpoints help limit how much log must be scanned.

### Shadow Paging
**Shadow paging** maintains two page tables: a **shadow** page table that points to the old, committed pages on disk, and a **current** page table used by the active transaction to track new page copies. When a page is modified, the transaction writes to a new copy and updates the current page table to point to it; the shadow table still points to the original pages.
- On **commit**: the current page table becomes the new official table (the shadow), and the old pages can be reclaimed later.
- On **abort**: discard the current page table and its new copies; the shadow table remains unchanged, so the database is as if the transaction never happened.
Shadow paging avoids traditional undo logging for page-level changes, but it can waste space (many page copies) and complicate sharing/concurrency; it is less common in modern high-concurrency systems than log-based recovery.

### Comparison

| Technique | Writes to DB before commit | On abort | On crash after commit | Notes |
|---|---|---|---|---|
| Deferred update | No (usually) | No undo needed | May need redo | Simple undo, redo can be needed |
| Immediate update | Yes (possible) | Undo required | Redo required | Most common in practice (with WAL) |
| Shadow paging | Via new page copies | Discard current table/copies | No undo/redo on pages (switch at commit) | Page-table based, can be space-inefficient |

### Conclusion
Deferred update reduces undo work by delaying writes, immediate update allows earlier disk changes but needs both undo and redo, and shadow paging switches page tables at commit to make changes visible atomically. Modern systems typically use immediate update with write-ahead logging and checkpoints.

**Extra explanation:** For recovery answers, state what is written to disk before failure and whether undo/redo is needed. Deferred update mainly needs redo in some designs, immediate update needs undo and redo, and shadow paging switches page tables at commit. Mention **checkpoints** briefly: they reduce recovery time by limiting how far back the log must be scanned.

---

## Q6) What is Database Indexing? Explain ISAM and the different types of indexes with a suitable diagram. How does indexing improve record retrieval? (5–8 marks)

### Introduction
A full table scan reads every block of a file to find matching records, which is slow for large tables. **Indexing** avoids this by building an auxiliary structure that maps a **search-key value** to the **address (block/pointer)** of the corresponding record. Indexing is a physical-storage topic closely tied to query processing and is commonly covered with transaction/storage management.

### Types of indexes
| Basis | Types | Meaning |
|---|---|---|
| Key used | **Primary** / **Secondary** | Primary is built on the file's ordering (primary) key; secondary is built on any other attribute (often non-unique), may require extra lookups. |
| Entries | **Dense** / **Sparse** | Dense has one index entry per record; sparse has one entry per data block (or per key range) and may require searching within the block. |
| Physical order | **Clustered** / **Non-clustered** | Clustered keeps data rows in index-key order (often one clustered index per table); non-clustered stores a separate index structure pointing to rows. |
| Levels | **Single-level** / **Multi-level** | Multi-level adds higher-level indexes over the index to shorten search time. |

Other useful distinctions: **unique** vs **non-unique** indexes, and **composite** indexes built on multiple attributes.

### ISAM (Indexed Sequential Access Method)
ISAM stores records in **key order** in data blocks and builds a **static multi-level index** over them. It also maintains an **overflow area** for new insertions because the original structure is not automatically rebalanced.

```text
              Master index (key ranges)
              ┌────────┬────────┬────────┐
              │ 1–100  │101–200 │201–300 │
              └───┬────┴───┬────┴───┬────┘
                  ↓        ↓        ↓
            Track/cylinder index → data blocks (sorted by key)
                                      ↓
                              Overflow area (inserts)
```

**Working:** Search the top-level index to find the key range, follow the lower-level index to the target data block, then search inside that block. Sequential processing in key order is also supported, which is efficient for range scans as long as overflow chains are short.

### How retrieval improves
Without an index, finding one record among 30,000 records may require scanning thousands of blocks. With a multi-level index, only a few index levels plus **one data block** are read (on average). Range queries benefit because records are physically ordered. The trade-off: ISAM is static, so frequent inserts create long overflow chains that degrade performance; updates may also be expensive. Dynamic structures like B+ trees are preferred for files that change often.

### Conclusion
Indexing trades extra storage and update cost for much faster equality and range retrieval. ISAM is the classic static indexed-sequential structure; dense/sparse and primary/secondary describe how index entries are organised. Choosing the right index type depends on query patterns, update frequency, and storage constraints.

**Extra explanation:** ISAM is static; inserts go to an overflow area and heavy overflow degrades performance. B+ trees are dynamic alternatives that rebalance automatically. In exams, state that ISAM narrows the search from the whole file to one index path and one data block, and mention the overflow-area drawback for full marks.

---

## Q7) Explain B-tree, B+ tree and hashing-based indexes with suitable diagrams. (5–8 marks)

### Introduction
ISAM's static index motivates **dynamic** index structures that grow and shrink with the data. The two major families are **tree indexes** (B-tree and B+ tree) and **hash indexes**. They support fast lookups while handling inserts and deletes without full reorganizations (for B/B+ trees) or with controlled bucket splitting (for dynamic hashing).

### B-tree
A **B-tree of order m** is a balanced multi-way search tree with the following properties:
- Every node has at most `m` children.
- Every node except the root has at least `⌈m/2⌉` children.
- All leaves are at the same level (balanced).
- A non-leaf node with `k` children contains `k−1` keys that separate the ranges of keys in its subtrees.
- **Keys and record pointers may appear in both internal and leaf nodes**, so a search can terminate at an internal node.

Search, insert, and delete take `O(log_m n)`. B-trees are good for equality and range queries, but range scans can be awkward because pointers to data may be scattered across internal nodes.

### B+ tree
A **B+ tree** is the most widely used index structure in database systems:
- Only **leaf nodes** store record pointers (or pointers to data blocks); **internal nodes store only search keys** to guide the search.
- Leaf nodes are **linked** by pointers in key order, so **range scans** and sequential access are very efficient.
- All paths from root to leaf have the same length, giving balanced access cost.
- Insertions and deletions may cause node splits or merges, but the tree remains balanced.

```text
                 ┌───────────┐
                 │ 10 | 20   │   (internal keys only)
                 └──┬───┬────┘
             ┌──────┘   └──────┐
          ┌─────────┐      ┌─────────┐
          │1 | 5 | 9 │→→→→→│11|15|19 │→→→ (leaf chain)
          └─────────┘      └─────────┘
             ↓   ↓            ↓   ↓
          record pointers to data blocks
```

In practice, B+ trees often have high fan-out (many keys per node) so the tree height is small and most searches need only 2–4 disk accesses.

### Hashing
A **hash index** applies a hash function `h(key)` to compute a **bucket address** directly, so equality lookup needs roughly one disk access on average when there are few collisions.

- **Static hashing:** fixed number of buckets; overflow chains grow as data grows, which degrades performance and may require a full rehash.
- **Dynamic hashing:** bucket count changes without reorganizing the entire file.
  - **Extendable hashing:** uses a global depth and a directory of bucket pointers; when a bucket overflows, it may split and the directory doubles in size in some cases. Good for controlled growth.
  - **Linear hashing:** expands buckets one at a time in round-robin order, avoiding a large directory but spreading splits over time.

```text
  key ──► h(key) ──► bucket 3 ──► [record ptrs / overflow chain]
```

Hash indexes are excellent for equality searches (`key = value`) but do **not** support range queries (`key > 100`) efficiently because hashing destroys key order.

### Comparison

| Feature | B/B+ tree | Hash index |
|---|---|---|
| Best for | Equality **and range** queries | Equality queries only |
| Ordering preserved | Yes (keys ordered in leaves/nodes) | No (hash scrambles order) |
| Range scan | Efficient (linked leaves in B+) | Not supported directly |
| Growth | Dynamic, balanced, automatic | Static or dynamic via splitting |
| Typical use | Most DB indexes | In-memory structures, some equality-only indexes |

### Conclusion
B+ trees are the default choice when range queries matter; hashing is fastest for exact key lookups. Both remove the need for full-file scans and are dynamic alternatives to ISAM. The choice depends on query workload: if most queries use equality on a key, hashing can be competitive; if range predicates or ordering are common, B+ trees are preferred.

**Extra explanation:** When comparing these structures, mention the operation each supports: tree indexes handle ranges because keys are ordered, while hash indexes lose ordering but give direct address computation. This distinction is frequently asked. Also note that B+ trees store all data pointers in leaves and use leaf chaining, which is why they dominate in database systems.