# Important Formulas / Procedures

## Attribute Closure (X^+)
1. `X^+ = X`
2. Repeat: if `Y→Z` and `Y ⊆ X^+`, add `Z` to `X^+`
3. Stop when no change.

## Candidate Key Test
- Find minimal X with `X^+ = all attributes`.
- Remove any attribute from a candidate key breaks the closure to full set? (minimality)

## Minimal Cover Steps
1. RHS to single attributes.
2. Remove extraneous LHS attributes: test by closure without that attribute.
3. Remove redundant FDs: test if implied by others.

## Normal Forms (quick)
- 2NF: no partial dependency of non-prime on composite key.
- 3NF: for every non-trivial `X→A`, X superkey OR A prime.
- BCNF: for every non-trivial `X→A`, X superkey.

## Serializability
- Conflict if same item, different transactions, at least one write.
- Precedence graph edge Ti→Tj on conflict order.
- Acyclic ⇒ conflict serializable.

## 2PL Phases
- Growing: only locks
- Shrinking: only unlocks
- Basic 2PL ⇒ conflict serializable (not necessarily recoverable/cascadeless without strict variants).