# Unit 3 — Short Questions (Priority 2)

## 1) What is a Serial Schedule?
A **serial schedule** executes transactions one completely after another with no interleaving of operations from different transactions. Serial schedules are always considered correct for consistency (no concurrency conflicts in execution order).

## 2) What is a Non-Serial Schedule?
A **non-serial schedule** allows operations of different transactions to be interleaved. It can improve concurrency but may lead to anomalies unless controlled (e.g., by locking/serializability protocols).

## 3) What is a Dirty Read?
A **dirty read** occurs when a transaction reads data written by another transaction that has **not yet committed**. If the writing transaction later aborts, the reader used invalid (dirty) data.

## 4) What is a Lost Update Problem?
The **lost update problem** happens when two transactions read the same data item and then both write based on that read; the second write overwrites the first update, so the first update is lost. Example: T1 and T2 both read X=10, add 5 and 3 respectively and write back → final may be 13 instead of 18.