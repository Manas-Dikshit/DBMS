# Unit 2 — Short Questions (Priority 2)

## 1) What is Referential Integrity?
**Referential integrity** ensures that a foreign key value must match a primary key value in the referenced relation or be NULL (if permitted). It prevents invalid references between tables.

## 2) What is a Foreign Key?
A **foreign key** is an attribute/set of attributes in one table that references the primary key of another table (or the same table), creating a link between relations.

## 3) What is a Join Operation?
A **join** combines tuples from two relations based on a related condition (commonly equality of common attributes). Types include theta join, equi join, natural join, outer joins, etc.

## 4) What is a Semi Join?
A **semi join** `R ⋉ S` returns tuples of `R` that have at least one matching tuple in `S` under the join condition (attributes of result are from `R` only). It is useful in distributed query processing.

## 5) What is a Left Outer Join?
A **left outer join** `R ⟕ S` returns all tuples from `R` and matched tuples from `S`; where there is no match, attributes of `S` are filled with **NULL**.