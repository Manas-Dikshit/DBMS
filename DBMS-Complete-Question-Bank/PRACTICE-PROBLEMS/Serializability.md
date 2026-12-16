# Practice Problems — Serializability

## Problem 1: Precedence graph
Given schedule (operations in order): `R1(X), R2(X), W1(X), W2(X)`.
Find conflicts and precedence graph, then test conflict serializability.

**Conflicts:**
- R1(X)-W2(X): T1 before T2 on X → edge `T1→T2`.
- R2(X)-W1(X): T2 before T1 on X → edge `T2→T1`.
- W1(X)-W2(X): T1 before T2 → edge `T1→T2`.

Edges: `T1→T2` and `T2→T1` ⇒ cycle exists. **Not conflict serializable.**

**Precedence graph (text):** T1 ↔ T2 (cycle).

## Problem 2
Schedule: `R1(A), W1(A), R2(A), W2(A), R1(B), W1(B), R2(B), W2(B)`.
Check conflicts:
- A: R1-W2 gives T1→T2, W1-R2 gives T1→T2, W1-W2 gives T1→T2.
- B: R1-W2 gives T1→T2, W1-R2 gives T1→T2, W1-W2 gives T1→T2.
No edge T2→T1 ⇒ graph `T1→T2`, acyclic. **Conflict serializable** (equivalent to T1 then T2).
