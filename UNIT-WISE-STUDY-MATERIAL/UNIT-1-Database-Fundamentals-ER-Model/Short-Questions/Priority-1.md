# Unit 1 — Short Questions (Priority 1)

## 1) What is an Entity?
An entity is a real-world object, person, place, event, or concept that can be clearly identified and stored in a database. In the ER model, entities are drawn as rectangles and each instance of an entity is described by attributes. For example, Student, Employee, and Car are common entities in a university or company database. Entities usually become tables when the ER design is converted into a relational schema.

## 2) What is a Weak Entity?
A weak entity is an entity that cannot be uniquely identified by its own attributes alone and depends on another entity called the owner or identifying entity. It has a partial key (discriminator) that distinguishes its instances only with respect to the owner. The full primary key is formed by combining the owner’s primary key with the partial key. An example is DEPENDENT, which is identified through EMPLOYEE in an identifying relationship.

## 3) What is Generalization?
Generalization is a bottom-up process in the Extended ER model where two or more entity types sharing common attributes and relationships are combined into a higher-level entity type called a superclass. It helps reduce redundancy by factoring out common features. For example, CAR and TRUCK can be generalized into VEHICLE with common attributes such as VehicleID and Price. Subclasses then keep only the attributes that are specific to them.

## 4) What is Specialization?
Specialization is a top-down process in the Extended ER model where a higher-level entity type is divided into lower-level subtypes based on distinguishing characteristics. Each subtype can have its own special attributes and relationships in addition to those inherited from the superclass. For example, EMPLOYEE can be specialized into ENGINEER, MANAGER, and TECHNICIAN. This approach is useful when some attributes apply only to certain groups.

## 5) What is Union in EER?
A union, also called a category, is a subclass that represents members drawn from the union of two or more different superclasses. An entity in the category is a member of some relevant superclass in the context of that relationship, but the superclasses may be of different kinds. For example, OWNER may be a union of PERSON, BANK, and COMPANY. This is different from ordinary specialization where all subclasses come from the same superclass.

## 6) What is Cardinality Ratio?
Cardinality ratio specifies the maximum number of relationship instances in which an entity can participate. The common ratios are 1:1, 1:N, and M:N. For example, one DEPARTMENT may have many EMPLOYEEs, giving a 1:N relationship, while STUDENT and COURSE may have an M:N relationship through enrolment. Cardinality helps define how entities are related at the instance level.

## 7) What is Participation Constraint?
Participation constraint describes whether every entity in an entity set must take part in a relationship. In total participation, also called mandatory participation, every entity must be related to some entity in the other set and is usually shown by a double line in ER diagrams. In partial participation, some entities may not participate and this is shown by a single line. For example, every EMPLOYEE may need to work in some DEPARTMENT, while not every EMPLOYEE may manage a DEPARTMENT.

## 8) What is an Identifying Relationship?
An identifying relationship is the relationship that connects a weak entity to its owner (strong) entity. The weak entity’s existence and identity depend on the owner, so the owner’s key is included as part of the weak entity’s primary key. In ER diagrams this is often shown with a double diamond. For example, DEPENDENT is linked to EMPLOYEE through an identifying relationship.

## 9) What is the difference between Strong and Weak Entity?
A strong entity has its own primary key and can exist independently, such as EMPLOYEE with EmpID. A weak entity does not have a full primary key by itself and depends on an owner entity, such as DEPENDENT identified by EmpID plus a partial key like DepName. Strong entities are usually drawn as single rectangles, while weak entities are drawn as double rectangles in common notation. The key difference is independence of identification.

## 10) What is Data Independence?
Data independence is the ability to change the schema at one level of a database system without requiring changes at the next higher level. Logical data independence means changes to the conceptual schema, such as adding a new attribute, have minimal effect on external views and applications. Physical data independence means changes to storage structures, indexes, or file organization do not affect the conceptual schema. Physical data independence is generally easier to achieve than logical data independence.
