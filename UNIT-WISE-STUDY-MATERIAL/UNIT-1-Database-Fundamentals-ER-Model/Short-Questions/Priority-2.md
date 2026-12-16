# Unit 1 — Short Questions (Priority 2)

## 1) Difference between Database and DBMS
| Database | DBMS |
|---|---|
| Organized collection of related data | Software/system that manages the database |
| Stores facts and records | Provides tools to define, create, store, retrieve, update, secure data |
| Example: university data files/tables set | Example: MySQL, Oracle, PostgreSQL |
| Passive collection | Active management system |

In short, the **database** is the data; the **DBMS** is the software to manage it.

## 2) What is an ISA relationship?
An **ISA relationship** represents an **is-a** hierarchy in EER (specialization/generalization). It shows that a subclass is a specialized form of a superclass (e.g., `CAR ISA VEHICLE`). It supports inheritance of attributes/relationships from superclass to subclass and is constrained by disjoint/overlapping and total/partial rules.

## 3) What is a Composite Attribute?
A **composite attribute** is an attribute that can be divided into meaningful subparts. Example: `Name` → `FirstName`, `LastName`; `Address` → `Street`, `City`, `PIN`. In relational design, composite attributes are usually stored as separate columns (unless specified otherwise).

## 4) What is a Derived Attribute?
A **derived attribute** is an attribute whose value can be calculated from other stored attributes or related data. Example: `Age` from `DateOfBirth`, `OrderTotal` from line items. In ER diagrams it is often shown with a dashed oval; in tables it is sometimes not stored to avoid inconsistency.

## 5) What is Referential Integrity?
**Referential integrity** is a constraint that ensures a foreign key value in a referencing table must either be **NULL** (if allowed) or match an existing **primary key** value in the referenced table. Example: `Student.DeptID` must exist in `Department.DeptID`. It prevents “dangling references.”

## 6) What is a Foreign Key?
A **foreign key** is an attribute (or set of attributes) in one relation that refers to the **primary key** of another relation (or the same relation). It establishes and enforces relationships between tables. Example: `Employee(DeptID)` is a foreign key referencing `Department(DeptID)`.