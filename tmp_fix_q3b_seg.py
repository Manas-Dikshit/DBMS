import pathlib

p = pathlib.Path(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS\2025\Long-Questions.md")
s = p.read_text(encoding="utf-8", errors="replace")
i = s.find("**Answer:**", s.find("### Q3(b)"))
j = s.find("---", i)
seg = s[i:j]
new_seg = """**Answer:**  
**Introduction:** Before building a database, designers need a clear picture of what information must be stored and how the parts are related. Data modelling provides that structured picture and reduces mistakes during implementation.

**Data modelling** is the process of creating abstract representations of data, relationships, and rules at different levels. The **conceptual level** (ER/EER) shows business entities and relationships in an easy-to-understand form. The **logical level** (for example, a relational schema) organizes data into tables or structures without final DBMS storage details. The **physical level** deals with files, indexes, and storage choices for a specific DBMS. Good data modelling improves communication among stakeholders, clarifies requirements, and acts as a guide for implementation and future changes.

**Generalization (bottom-up):** Several entity types that share common attributes and associations are combined into a higher-level superclass.  
*Example:* `CAR(RegNo, Price, MaxSpeed)` and `TRUCK(RegNo, Price, Tonnage)` share `RegNo` and `Price`, so they can be generalized into `VEHICLE(RegNo, Price)`; `CAR` and `TRUCK` keep their specialized attributes.

**Specialization (top-down):** A superclass is divided into subclasses based on distinct roles or properties.  
*Example:* `EMPLOYEE(EmpID, Name, Salary)` can be specialized into `ENGINEER(Degree)`, `MANAGER(DeptManaged)`, and `TECHNICIAN(SkillLevel)`, each with attributes meaningful only to that subgroup.

**Constraints:** **Disjoint (d)** means an entity can belong to at most one subclass, while **Overlapping (o)** means it may belong to more than one. **Total** participation means every superclass entity must belong to some subclass; **Partial** means some superclass entities need not belong to any subclass.

**Union (category):** A category represents a subclass that is the union of two or more different superclasses. A member of the category is associated with one of those superclass kinds in the design.  
*Example:* `OWNER` may be modeled as a union of `PERSON`, `BANK`, and `COMPANY`.

**Conclusion:** Generalization and specialization organize is-a relationships by sharing common features or defining subroles, while union/category handles membership from different superclass types. Correct use of disjoint/overlap and total/partial constraints makes the EER design precise and unambiguous.

"""
if i == -1 or j == -1:
    print("NOT FOUND")
else:
    s2 = s[:i] + new_seg + s[j:]
    p.write_text(s2, encoding="utf-8")
    print("REPLACED SEG")
