# Unit 2 — Short Questions (Priority 1)

## 1) What is Functional Dependency?
A functional dependency X → Y means that in a relation, whenever two tuples have the same values for the attributes in X, they must also have the same values for the attributes in Y. It expresses a constraint on the data and is denoted by X → Y, where X is the determinant and Y is the dependent. For example, RollNo → Name means the same roll number always has the same name. Functional dependencies are used to find keys and to guide normalization.

## 2) What is Multivalued Dependency?
A multivalued dependency X ↠ Y means that for a fixed value of X, the set of Y values associated with X is independent of the values of the other attributes in the relation. It is written as X ↠ Y and is important in the context of Fourth Normal Form. For example, EmpID ↠ Skill and EmpID ↠ Project may hold independently, causing redundancy if stored together. Removing such redundancy is done by decomposing the relation into smaller tables.

## 3) What is a Candidate Key?
A candidate key is a minimal set of attributes that can uniquely identify every tuple in a relation. Minimal means that no proper subset of the attributes can still uniquely identify all tuples. A relation may have more than one candidate key, and one of them is chosen as the primary key while others may become alternate keys. Candidate keys are found using functional dependencies and attribute closure tests.

## 4) What is Attribute Closure?
Attribute closure of a set of attributes X, written X⁺, is the set of all attributes that can be functionally determined by X using a given set of functional dependencies F. It is computed by repeatedly applying FDs to add new attributes until no more can be derived. Attribute closure is used to find candidate keys, to test whether an FD holds, and to check whether X is a superkey. It is a basic tool in normalization algorithms.

## 5) What is Minimal Cover?
A minimal cover of a set of functional dependencies is an equivalent set of FDs that is simplified as much as possible. It has three properties: each FD has a single attribute on the right side, no FD is redundant, and no attribute is extraneous on the left side. Computing a minimal cover makes dependency analysis easier before decomposition. The closure of the minimal cover is the same as the closure of the original set of FDs.

## 6) What is Normalization?
Normalization is the process of organizing data in a database by decomposing relations to reduce redundancy and avoid anomalies. These anomalies include insertion, deletion, and update problems that occur when the same fact is stored in multiple places. Normalization is carried out step by step through normal forms such as 1NF, 2NF, 3NF, BCNF, and higher forms using FDs and MVDs. The goal is a well-structured schema that is easier to maintain and less error-prone.

## 7) What is 2NF, 3NF and BCNF?
Second Normal Form (2NF) requires that a relation be in 1NF and that no non-prime attribute be partially dependent on any candidate key. Third Normal Form (3NF) requires that the relation be in 2NF and that no non-prime attribute be transitively dependent on a candidate key. Boyce–Codd Normal Form (BCNF) is stricter: for every non-trivial FD X → A, X must be a superkey. BCNF removes certain anomalies that 3NF may still allow in special cases.

## 8) What is Relational Algebra?
Relational algebra is a procedural query language for the relational model that specifies how to obtain the result through a sequence of operations. Its operators include selection, projection, union, set difference, Cartesian product, rename, join, and division. Each operation takes one or two relations as input and produces a new relation as output. It forms the theoretical basis for query processing and for understanding SQL query execution.

## 9) What is Generalized Projection?
Generalized projection extends the basic projection operator by allowing arithmetic expressions, functions, or computed values in the projection list. For example, π_{RollNo, Marks × 0.4 AS Internal}(STUDENT_MARKS) projects selected attributes and creates a new computed attribute. It is useful when the result must include derived values rather than only existing columns. This feature makes relational algebra more expressive for practical queries.

## 10) What is Tuple Relational Calculus?
Tuple Relational Calculus (TRC) is a non-procedural query language in which a query is written as { t | P(t) }, meaning all tuples t that satisfy the predicate P. It uses tuple variables, logical connectives such as AND, OR, and NOT, and quantifiers such as exists and for all. Unlike relational algebra, TRC describes what the result should be rather than how to compute it step by step. It is closely related to the logical foundation of SQL and relational database theory.
