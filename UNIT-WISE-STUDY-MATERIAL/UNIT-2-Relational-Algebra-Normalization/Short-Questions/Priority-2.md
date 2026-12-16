# Unit 2 — Short Questions (Priority 2)

## 1) What is Referential Integrity?
Referential integrity is a constraint that ensures relationships between tables remain valid. It requires that a foreign key value in a referencing table must match a primary key value in the referenced table or be NULL if NULL is allowed. This rule prevents dangling references, such as enrolling a student who does not exist in the student table. Enforcing referential integrity helps keep the database consistent when rows are inserted, updated, or deleted.

## 2) What is a Foreign Key?
A foreign key is an attribute or a set of attributes in one relation that refers to the primary key of another relation, or sometimes to the same relation. It establishes a link between tables and allows the database to represent relationships such as department membership or course enrolment. Foreign keys support referential integrity by restricting invalid references. They are essential in relational design for connecting related data across tables.

## 3) What is a Join Operation?
A join operation combines tuples from two relations based on a related condition, most often an equality between common or corresponding attributes. It is used to retrieve information that is spread across multiple tables, such as student details together with their department names. Common join types include theta join, equi join, natural join, and outer joins. Joins are one of the most important operations for querying relational databases.

## 4) What is a Semi Join?
A semi join R ⋉ S returns tuples from relation R that have at least one matching tuple in relation S according to the join condition. The result keeps only attributes of R and does not include columns from S. It is useful when we only need to know which R tuples are related to some S tuple, such as students who have enrolled in at least one course. Semi joins are also important in distributed query processing to reduce data transfer.

## 5) What is a Left Outer Join?
A left outer join R ⟕ S returns all tuples from the left relation R and the matching tuples from the right relation S. Where no matching tuple exists in S, the attributes of S are filled with NULL values. This is useful when we want to keep every record from the left table even if related data is missing, such as listing all students and their enrolments if any. It preserves completeness of the left side of the join.
