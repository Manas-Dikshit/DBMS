# Unit 3 — Short Questions (Priority 2)

## 1) What is a Serial Schedule?
A serial schedule is one in which transactions are executed one after another with no interleaving of their operations. Because there is no overlap between different transactions, a serial schedule is always considered correct with respect to database consistency. The downside is poor concurrency, since only one transaction runs at a time. Serial schedules are used as the reference point for judging whether an interleaved schedule is acceptable.

## 2) What is a Non-Serial Schedule?
A non-serial schedule allows operations from different transactions to be interleaved in time. This improves system throughput and resource use, especially when transactions wait for disk or I/O. However, interleaving can create anomalies such as lost updates or dirty reads if not controlled. Concurrency control methods like locking or timestamps are used to make non-serial schedules behave like some serial schedule.

## 3) What is a Dirty Read?
A dirty read occurs when a transaction reads a data value written by another transaction that has not yet committed. If that writing transaction later aborts, the value the reader used was never truly part of the database state. This can lead to incorrect results, wrong decisions, or inconsistent reports. Preventing dirty reads is a common goal of isolation levels and strict locking.

## 4) What is a Lost Update Problem?
The lost update problem happens when two transactions read the same data item, compute new values independently, and then write them back without proper coordination. The later write overwrites the earlier one, so the first update disappears. For example, if both transactions read X = 10, add different amounts, and write back, the final value may reflect only one change. This problem is avoided by locking, atomic operations, or higher isolation levels.
