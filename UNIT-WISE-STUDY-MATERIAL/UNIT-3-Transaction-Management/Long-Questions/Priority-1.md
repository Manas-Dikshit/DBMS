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

---

## Q6) What is Database Indexing? Explain ISAM and the different types of indexes with a suitable diagram. How does indexing improve record retrieval? (5–8 marks)

### Introduction
A full table scan reads every block of a file. **Indexing** avoids this by building an auxiliary structure that maps a **search-key value** to the **address (block/pointer)** of the corresponding record. It is a physical-storage topic, so it belongs with transaction and storage management.

### Types of indexes
| Basis | Types | Meaning |
|---|---|---|
| Key used | **Primary** / **Secondary** | Primary is built on the file's ordering key; secondary is built on any other (possibly non-unique) attribute |
| Entries | **Dense** / **Sparse** | Dense has one entry per record; sparse has one entry per data block |
| Physical order | **Clustered** / **Non-clustered** | Clustered keeps data rows in index-key order; non-clustered keeps a separate index |
| Levels | **Single-level** / **Multi-level** | Multi-level adds higher-level indexes over the index to shorten the search |

### ISAM (Indexed Sequential Access Method)
ISAM stores records in **key order** in data blocks and builds a **static multi-level index** over them. It also maintains an **overflow area** for new insertions.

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

**Working:** Search the top-level index to find the key range, follow the lower-level index to the target data block, then search inside that block. Sequential processing in key order is also supported.

### How retrieval improves
Without an index, finding one record among 30,000 records may require scanning thousands of blocks. With ISAM, only a few index levels plus **one data block** are read. Range queries are efficient because records are physically ordered. The trade-off: ISAM is static, so frequent inserts create long overflow chains; B+ trees are preferred for dynamic files.

### Conclusion
Indexing trades extra storage and update cost for much faster equality and range retrieval. ISAM is the classic static indexed-sequential structure; dense/sparse and primary/secondary describe how index entries are organised.

**Extra explanation:** ISAM is static; inserts go to an overflow area and heavy overflow degrades performance. B+ trees are dynamic alternatives that rebalance automatically. In exams, state that ISAM narrows the search from the whole file to one index path and one data block.

---

## Q7) Explain B-tree, B+ tree and hashing-based indexes with suitable diagrams. (5–8 marks)

### Introduction
ISAM's static index motivates **dynamic** index structures that grow and shrink with the data. The two major families are **tree indexes** (B-tree/B+ tree) and **hash indexes**.

### B-tree
A **B-tree of order m** is a balanced multi-way tree in which every node has at most `m` children, every node except the root has at least `⌈m/2⌉` children, all leaves are at the same level, and **keys and record pointers may appear in both internal and leaf nodes**. Search, insert and delete take `O(logₘ n)`.

### B+ tree
A **B+ tree** is the commonly used database variant:
- Only **leaf nodes** store record pointers; internal nodes store only search keys.
- Leaf nodes are **linked** by pointers, so range scans are efficient.
- All paths from root to leaf have the same length, keeping access cost balanced.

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

### Hashing
A **hash index** applies a hash function `h(key)` to compute a **bucket address** directly, so equality lookup needs roughly one disk access on average.
- **Static hashing:** fixed number of buckets; overflow chains grow as data grows.
- **Dynamic hashing:** bucket count changes without reorganising the whole file.
  - **Extendable hashing:** uses a global depth and a directory of bucket pointers; splits individual buckets.
  - **Linear hashing:** expands buckets one at a time in round-robin order.

```text
  key ──► h(key) ──► bucket 3 ──► [record ptrs / overflow chain]
```

### Comparison
| Feature | B/B+ tree | Hash index |
|---|---|---|
| Best for | Equality **and range** queries | Equality queries only |
| Growth | Dynamic, balanced | Static or dynamic via splitting |
| Range scan | Efficient (linked leaves in B+) | Not supported directly |

### Conclusion
B+ trees are the default choice when range queries matter; hashing is fastest for exact key lookups. Both remove the need for full-file scans and are dynamic alternatives to ISAM.

**Extra explanation:** When comparing these structures, mention the operation each supports: tree indexes handle ranges because keys are ordered, while hash indexes lose ordering but give direct address computation. This distinction is frequently asked.
