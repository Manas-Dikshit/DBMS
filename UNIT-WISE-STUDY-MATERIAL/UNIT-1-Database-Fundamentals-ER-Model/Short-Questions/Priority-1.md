# Unit 1 — Short Questions (Priority 1)

## 1) What is an Entity?
An **entity** is a real-world object or concept that can be distinctly identified (e.g., `Student`, `Employee`, `Car`). In ER modeling, entities are represented by rectangles and become tables in relational mapping (generally). Each entity instance has attributes that describe it.

## 2) What is a Weak Entity?
A **weak entity** is an entity that cannot be uniquely identified by its own attributes alone and depends on an **owner (identifying) entity** through an identifying relationship. It has a **partial key** (discriminator) and uses the owner’s primary key plus the partial key to form its full primary key. Example: `DEPENDENT` depends on `EMPLOYEE`.

## 3) What is Generalization?
**Generalization** is a bottom-up EER process where several entity types with common attributes/relationships are combined into a single higher-level entity type (superclass). Example: `CAR` and `TRUCK` generalize into `VEHICLE` with common attributes like `VehicleID` and `Price`.

## 4) What is Specialization?
**Specialization** is a top-down EER process where a higher-level entity type is divided into lower-level subtypes based on specific differences. Example: `EMPLOYEE` specialized into `ENGINEER`, `MANAGER`, and `TECHNICIAN`, each with unique attributes.

## 5) What is Union in EER?
A **union** (category) is a subclass that represents a collection of entities that is a subset of the **union** of two or more different superclasses. A member of the category is a member of some (relevant) superclass entity type. Example: `OWNER` as a union of `PERSON`, `BANK`, and `COMPANY`.

## 6) What is Cardinality Ratio?
**Cardinality ratio** specifies the maximum number of relationship instances an entity can participate in. Common types: **1:1**, **1:N**, and **M:N**. Example: One `DEPARTMENT` has many `EMPLOYEE`s (1:N); `STUDENT`–`COURSE` enrollment is often M:N.

## 7) What is Participation Constraint?
**Participation constraint** defines whether every entity in an entity set must participate in a relationship.
- **Total participation (mandatory):** Every entity must participate (shown by double line in ER diagrams).
- **Partial participation (optional):** Some entities may not participate (single line). Example: Every `EMPLOYEE` must work in some `DEPARTMENT` (total) vs. some `EMPLOYEE` may not manage any `DEPARTMENT` (partial).

## 8) What is an Identifying Relationship?
An **identifying relationship** links a weak entity to its owner (strong) entity. The weak entity’s identity depends on the owner, and the relationship is used in mapping so that the owner’s key becomes part of the weak entity’s primary key. It is typically drawn with a double diamond in ER notation.

## 9) What is the difference between Strong and Weak Entity?
| Strong Entity | Weak Entity |
|---|---|
| Has its own primary key | No full primary key alone |
| Exists independently | Depends on owner entity |
| Example: `EMPLOYEE(EmpID, ...)` | Example: `DEPENDENT` needs `EmpID + DepName` |
| Single rectangle | Double rectangle (common notation) |

## 10) What is Data Independence?
**Data independence** is the ability to change the schema at one level of the database system without changing the schema at the next higher level.
- **Logical data independence:** Change conceptual schema (e.g., add attribute) with minimal impact on external schemas/applications.
- **Physical data independence:** Change internal/physical storage (indexes, files) without changing conceptual schema. It is generally easier to achieve than logical data independence.