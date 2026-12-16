# Unit 3 — Short Questions (Priority 1)

## 1) What are ACID properties?
**ACID** stands for **Atomicity** (all-or-nothing), **Consistency** (valid state to valid state), **Isolation** (concurrent transactions do not interfere improperly), and **Durability** (committed changes persist after crashes).

## 2) What is a Transaction?
A **transaction** is a logical unit of database work that consists of one or more operations and must satisfy ACID properties (executed as a single indivisible unit from the user’s perspective).

## 3) What is Conflict Serializability?
A schedule is **conflict serializable** if it can be converted into a serial schedule by swapping non-conflicting operations. It is tested using a **precedence graph**: if the graph has no cycle, the schedule is conflict serializable.

## 4) What is a Precedence Graph?
A **precedence graph** (serializability graph) has transactions as nodes and a directed edge `Ti → Tj` if `Ti` performs a conflicting operation before `Tj` on the same data item. A cycle means the schedule is **not** conflict serializable.

## 5) What is a Recoverable Schedule?
A schedule is **recoverable** if whenever a transaction `Tj` reads a data item written by `Ti` (`Tj` reads from `Ti`), then `Ti` commits **before** `Tj` commits. This prevents reading uncommitted data in a way that forces incorrect commit order.

## 6) What is Two-Phase Locking (2PL)?
**2PL** requires each transaction to have a **growing phase** (acquire locks only) and a **shrinking phase** (release locks only). Basic 2PL guarantees conflict serializability.

## 7) What is Shared Lock and Exclusive Lock?
- **Shared lock (S):** Allows reading; multiple transactions can hold S on the same item simultaneously.
- **Exclusive lock (X):** Allows reading and writing; only one transaction can hold X (and no S) on the item at a time. X is stronger than S.

## 8) What is Deadlock?
A **deadlock** is a state where two or more transactions wait forever for locks held by each other, forming a cycle. It must be resolved by aborting one or more transactions (victim selection).

## 9) What is Growing and Shrinking Phase in 2PL?
- **Growing phase:** Transaction may obtain new locks but cannot release any lock.
- **Shrinking phase:** Transaction may release locks but cannot obtain any new lock. These phases ensure serializability in basic 2PL.

## 10) What is Shadow Paging?
**Shadow paging** is a recovery technique that keeps a **shadow (old) page table** pointing to original pages and a **current page table** for updates. On commit, the current page table becomes the official one; on abort, discard it and use the shadow. It can reduce logging overhead but has paging/cost trade-offs.

## 11) What is Database Indexing and why is it needed?
An **index** is an auxiliary structure that maps a search-key value to the block/address of the matching record. It avoids full table scans, so equality and range queries need only a few index accesses plus the target data block. The cost is extra storage and slower inserts/updates.

## 12) What is ISAM?
**ISAM (Indexed Sequential Access Method)** stores records in key order and uses a **static multi-level index** (master index, then track/cylinder index) to locate a data block. It supports both sequential access in key order and indexed direct access. Insertions go to an **overflow area**, which can degrade performance if many inserts occur.

## 13) What is the difference between a primary index and a secondary index?
A **primary index** is built on the file's ordering key and is usually sparse (one entry per data block). A **secondary index** is built on any other attribute, may be on non-unique values, and is usually dense, with an extra level of indirection to reach records.

## 14) What is the difference between a dense index and a sparse index?
A **dense index** has one index entry for every record, so lookup reaches a record directly. A **sparse index** has one entry per data block; the desired record is found by searching within that block. Dense indexes are faster but larger; sparse indexes are smaller but need one extra block search.

## 15) What is a B+ tree index and how does it differ from a B-tree?
A **B+ tree** is a balanced multi-way tree where **only leaf nodes hold record pointers** and the leaves are linked for range scans; internal nodes hold only keys. In a **B-tree**, keys and record pointers can appear in both internal and leaf nodes. B+ trees are preferred in DBMS because ordered leaf chains make range queries efficient.

## 16) What is a hash index? Name its types.
A **hash index** computes a bucket address directly from the key using a hash function `h(key)`, giving fast equality lookup. Types: **static hashing** (fixed buckets, overflow chains) and **dynamic hashing**, which grows gracefully — **extendable hashing** (global depth plus a bucket directory) and **linear hashing** (buckets expanded one at a time). Hash indexes do not support efficient range queries.