# Last Minute Revision

## Unit 1
- ER components: entity, attribute, relationship, constraints (cardinality, participation).
- Weak entity needs owner + partial key. Generalization bottom-up, specialization top-down, category = union of different superclasses.
- Three-schema: external, conceptual, internal. Data independence: logical vs physical.

## Unit 2
- FD: X→Y. Closure for keys/minimal cover steps.
- 2NF: remove partial dependency. 3NF: remove transitive dependency of non-prime (or LHS superkey/prime RHS rule). BCNF: LHS must be superkey.
- RA core: σ, π, ⋈, ∪, −, ×, ρ.

## Unit 3
- ACID + transaction states.
- S/X locks, 2PL phases; strict/rigorous hold locks to end; conservative locks all at start.
- Conflict serializability via precedence graph (cycle => not serializable). Recoverable: Tj reads from Ti => Ti commits before Tj.

## Unit 4
- Query optimization: parse → plan generation → cost estimation → best plan. Heuristics: push σ, π early.
- Big Data 5Vs. NoSQL types: key-value, document, column, graph. Warehouse vs DB, OLTP vs OLAP.