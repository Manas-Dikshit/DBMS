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