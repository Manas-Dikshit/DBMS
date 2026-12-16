# Unit 3 — Short Questions (Priority 1)

## 1) What are ACID properties?
ACID properties describe the correctness guarantees of a database transaction. Atomicity means the transaction is all-or-nothing, so either every operation is applied or none are after a failure. Consistency requires the database to move from one valid state to another by satisfying defined rules and constraints. Isolation prevents concurrent transactions from producing the wrong result by hiding intermediate effects, and durability ensures that once a transaction commits, its changes survive crashes through logging and recovery.

## 2) What is a Transaction?
A transaction is a logical unit of work that groups one or more database operations into a single step from the user's point of view. It may include reads and writes that together perform a meaningful task, such as transferring money between accounts. The DBMS treats the transaction as indivisible: it should complete successfully or have no lasting effect. Correct transaction processing protects data even when users run operations concurrently or the system fails.

## 3) What is Conflict Serializability?
Conflict serializability is a correctness criterion for concurrent schedules. Two operations conflict if they belong to different transactions, access the same data item, and at least one of them is a write. A schedule is conflict serializable if it can be transformed into some serial schedule by swapping only non-conflicting operations. In practice, this property is checked using a precedence graph: if the graph contains no cycle, the schedule is conflict serializable.

## 4) What is a Precedence Graph?
A precedence graph, also called a serializability graph, shows ordering dependencies among transactions in a schedule. Each transaction is represented by a node, and a directed edge from Ti to Tj means Ti performed a conflicting operation before Tj on the same data item. The graph helps test conflict serializability because an acyclic graph implies the schedule can be ordered into a serial equivalent. If a cycle appears, the schedule is not conflict serializable.

## 5) What is a Recoverable Schedule?
A recoverable schedule is one that avoids committing a transaction before the transactions it depended on have committed. In particular, if Tj reads data written by Ti, then Ti must commit before Tj commits. This rule prevents situations where a reader commits based on uncommitted data that is later undone. Without recoverability, crashes or rollbacks can force awkward and sometimes incorrect commit behaviour.

## 6) What is Two-Phase Locking (2PL)?
Two-phase locking is a concurrency control protocol that uses lock requests and releases in two ordered phases. In the growing phase, a transaction may acquire locks but cannot release any lock. In the shrinking phase, it may release locks but cannot acquire new ones. Basic 2PL guarantees conflict serializability for schedules, although it does not by itself prevent deadlocks.

## 7) What is Shared Lock and Exclusive Lock?
A shared lock (S) allows a transaction to read an item while permitting other transactions to hold shared locks on the same item at the same time. An exclusive lock (X) allows both reading and writing, but it gives sole access to that item for the locking transaction. No other transaction may hold an S or X lock on the item while X is held. This shared/exclusive scheme improves concurrency compared with a single binary lock mode.

## 8) What is Deadlock?
Deadlock is a situation in which two or more transactions wait indefinitely because each holds a lock that another transaction needs. The waiting forms a cycle, so none of the transactions can proceed without intervention. Deadlocks are common in locking systems and are usually handled by detection and victim selection followed by rollback, or by prevention and avoidance strategies.

## 9) What is Growing and Shrinking Phase in 2PL?
In the growing phase of 2PL, a transaction may request and obtain new locks, but it must not release any lock it already holds. Once the transaction releases its first lock, it enters the shrinking phase, where it may release locks but may not acquire any new ones. This phase separation is what gives basic 2PL its serializability guarantee. Breaking this rule can allow non-serializable interleavings.

## 10) What is Shadow Paging?
Shadow paging is a recovery technique that maintains two page tables: a shadow page table for the old committed state and a current page table for updates made by the active transaction. Modified pages are copied or written elsewhere, so the original pages remain unchanged until commit. On commit, the current page table is made the new official table; on abort, it is discarded and the shadow table is used. This approach can reduce some logging work but requires careful page management.

## 11) What is Database Indexing and why is it needed?
Database indexing is the use of an auxiliary structure that maps search-key values to the locations of records in a file. It is needed because searching a large table by scanning every block is slow and wastes I/O. With a suitable index, the DBMS can locate the relevant blocks quickly and then retrieve only those pages. Indexes improve query speed but require extra storage and can slow down inserts, updates, and deletes.

## 12) What is ISAM?
ISAM (Indexed Sequential Access Method) is an indexed file organization in which records are stored in key order and accessed through a static multi-level index such as a master index and a lower-level index. The index points to data blocks, so a search follows the index path before examining the target block. ISAM also supports sequential processing in key order. Insertions are placed in an overflow area, and heavy overflow can reduce performance over time.

## 13) What is the difference between a primary index and a secondary index?
A primary index is built on the ordering key of a file and usually has one entry per data block, so it is typically sparse. A secondary index is built on some other attribute that may not determine the physical order of records, so it is often dense and may require extra lookups. Secondary indexes are useful for search keys other than the primary ordering key. Because they are built on different keys, the number of index entries and the access path can differ significantly.

## 14) What is the difference between a dense index and a sparse index?
A dense index contains one index entry for every record in the file, which allows the search to point directly to the record or its location. A sparse index contains entries for only some search-key values, usually one per data block, so the system may need to search within the block after finding the right index entry. Dense indexes are faster for some lookups but larger in size. Sparse indexes are smaller but add a small extra search step inside the block.

## 15) What is a B+ tree index and how does it differ from a B-tree?
A B+ tree is a balanced multi-way search tree in which all record pointers are stored in the leaf nodes, and the leaves are linked together for efficient range scans. Internal nodes store only keys to guide the search down to the correct leaf. In a B-tree, keys and record pointers may appear in both internal and leaf nodes, which can make range queries less convenient. For this reason, B+ trees are more common in database systems than B-trees.

## 16) What is a hash index? Name its types.
A hash index uses a hash function on the search key to compute the address of a bucket that holds the record pointers or records. This gives very fast equality lookups, often close to one or a few disk accesses, but it does not support efficient range searches. Static hashing uses a fixed number of buckets and may suffer from overflow chains as the file grows. Dynamic hashing expands gracefully and includes methods such as extendable hashing and linear hashing.
