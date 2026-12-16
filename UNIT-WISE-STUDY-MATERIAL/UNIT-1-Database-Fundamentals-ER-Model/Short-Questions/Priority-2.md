# Unit 1 — Short Questions (Priority 2)

## 1) Difference between Database and DBMS
A database is an organized collection of related data stored for a particular purpose, such as student records or employee information. It represents the actual data and facts. A DBMS is the software system that manages that database by providing tools to define, create, store, retrieve, update, control access, and secure the data. In simple terms, the database is the data, while the DBMS is the software used to manage it.

## 2) What is an ISA relationship?
An ISA relationship represents an is-a hierarchy in the Extended ER model. It shows that a subclass is a specialized form of a superclass, such as CAR ISA VEHICLE. This relationship allows subclasses to inherit attributes and relationships from the superclass while also having their own specific attributes. ISA hierarchies are controlled by constraints such as disjoint or overlapping and total or partial participation.

## 3) What is a Composite Attribute?
A composite attribute is an attribute that can be divided into smaller meaningful subparts. For example, Name can be split into FirstName and LastName, and Address can be split into Street, City, and PIN. In ER diagrams, composite attributes are shown with sub-attributes connected to the main attribute. During relational mapping, they are usually stored as separate columns unless the design states otherwise.

## 4) What is a Derived Attribute?
A derived attribute is an attribute whose value can be calculated from other stored attributes or related data rather than being stored directly. For example, Age can be derived from DateOfBirth, and OrderTotal can be calculated from order line items. In ER diagrams it is often represented by a dashed oval. It is sometimes not stored in the database to avoid redundancy and inconsistency when the source data changes.

## 5) What is Referential Integrity?
Referential integrity is a constraint that maintains valid relationships between tables. It requires that a foreign key value in a referencing table must either be NULL, if allowed, or must match an existing primary key value in the referenced table. For example, Student.DeptID must refer to a valid Department.DeptID. This rule prevents dangling references and helps keep related data consistent.

## 6) What is a Foreign Key?
A foreign key is an attribute or a set of attributes in one relation that refers to the primary key of another relation, or in some cases to the same relation. It is used to establish and enforce relationships between tables. For example, Employee(DeptID) can be a foreign key referencing Department(DeptID). Foreign keys are essential for representing links such as works-in or enrolled-in relationships in relational databases.
