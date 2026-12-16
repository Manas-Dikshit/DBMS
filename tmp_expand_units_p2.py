import pathlib, re

base = pathlib.Path(r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL")
extras2 = {
"UNIT-1-Database-Fundamentals-ER-Model": [
"\n\n**Extra explanation:** Information becomes useful only after data is given context and processed. In an exam answer, connect the four database problems explicitly: redundancy creates duplicate copies, inconsistency makes copies disagree, integrity rules keep values valid, and program–data independence protects programs from storage and schema changes.\n",
"\n\n**Extra explanation:** Attribute classification helps mapping. Composite attributes become multiple columns, multi-valued attributes usually become a separate relation, derived attributes may be computed instead of stored, and key attributes identify entity instances. Always give one example for each type.\n",
"\n\n**Extra explanation:** The core ER components are entity, attribute, relationship, key, cardinality ratio, and participation constraint. Distinguish an entity type from an entity instance; likewise, distinguish a relationship type from a relationship instance. This terminology is frequently tested.\n",
"\n\n**Extra explanation:** The internal schema is about efficiency and storage details, while the logical schema is about meaning, structure, and constraints. The conceptual-to-internal mapping is what makes physical data independence possible.\n",
"\n\n**Extra explanation:** Data modelling is a communication tool as well as a design tool. Conceptual models are closer to user language; logical models are closer to database implementation; physical models are closest to storage hardware and DBMS parameters.\n",
],
"UNIT-2-Relational-Algebra-Normalization": [
"\n\n**Extra explanation:** An FD is a constraint on all legal instances of a relation, not a statement about one snapshot only. When proving or disproving an FD, use closure and look for a counterexample with two tuples that agree on the left side but differ on the right side.\n",
"\n\n**Extra explanation:** The practical value of 4NF and 5NF is mostly in design theory. 4NF deals with independent multivalued facts, while 5NF deals with join dependencies among three or more relations. Most routine database designs stop at 3NF or BCNF unless redundancy clearly remains.\n",
"\n\n**Extra explanation:** Tuple relational calculus is non-procedural: it states a condition for result tuples. Membership (`t ∈ R`), logical connectives, and quantifiers are the key notation. Keep every quantified variable connected by a condition, or the expression may become unsafe.\n",
"\n\n**Extra explanation:** Semi join is useful in distributed databases because it transfers only the joining attribute values, reducing network cost. Left outer join is useful when unmatched rows must still appear; the missing side is padded with NULLs.\n",
"\n\n**Extra explanation:** Relational constraints protect correctness from accidental or malicious invalid input. Domain constraints restrict types and ranges, keys identify records, entity integrity protects primary keys, and referential integrity protects links among relations.\n",
],
"UNIT-3-Transaction-Management": [
"\n\n**Extra explanation:** Deadlock and starvation are different. Deadlock means a cycle of blocked transactions; starvation means one transaction waits indefinitely because it is never selected. Deadlock detection uses cycle checks; starvation prevention uses fairness or priority aging.\n",
"\n\n**Extra explanation:** Conflict serializability is easier to test than view serializability, so most practical protocols target it. View equivalence compares initial reads, read-from relationships, and final writes; every conflict serializable schedule is view serializable, but not every view serializable schedule is conflict serializable.\n",
"\n\n**Extra explanation:** In schedule questions, list operations in a single timeline before drawing any graph. Then mark conflicting pairs only when they involve different transactions, the same item, and at least one write. This prevents false edges.\n",
"\n\n**Extra explanation:** Lost update and dirty read are classic isolation failures. Lost update comes from blind overwrites based on stale reads; dirty read comes from using uncommitted writes. Locking and suitable isolation levels prevent both.\n",
"\n\n**Extra explanation:** Physical tuning should be guided by measured workload. Create indexes for frequent predicates, avoid too many indexes on update-heavy tables, partition very large relations, and refresh optimizer statistics so plans remain accurate.\n",
],
"UNIT-4-Query-Processing-Advanced-Databases": [
"\n\n**Extra explanation:** A query tree is a visual form of relational algebra; the root is the final operator. During optimization, equivalent rewrites should preserve the same result while reducing intermediate relation sizes.\n",
"\n\n**Extra explanation:** A warehouse differs from an operational database by purpose, not just size. It supports historical analysis, integration, and decision-making; OLTP databases support current, detailed, high-volume transactions.\n",
"\n\n**Extra explanation:** OLAP operations should be connected to examples: roll-up aggregates city to country, drill-down goes from country to city, slice fixes one dimension, dice selects a subcube, and pivot changes the viewing orientation.\n",
"\n\n**Extra explanation:** Key-value stores win on simple high-speed lookups; graph databases win on relationship traversal. Mentioning use cases—cache/session storage for key-value and social/fraud networks for graph—makes the answer practical.\n",
"\n\n**Extra explanation:** Column stores keep values of the same column together, improving compression and scan speed for analytics. They are less ideal for workloads dominated by single-row updates, where row stores are usually better.\n",
],
}
for u, extras in extras2.items():
    p = base/u/"Long-Questions"/"Priority-2.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r'(?=^## Q)', s, flags=re.M)
    for i, extra in enumerate(extras):
        if i+1 >= len(parts): break
        if extra.strip()[:50] in parts[i+1]: continue
        parts[i+1] = parts[i+1].rstrip() + "\n" + extra + "\n"
    p.write_text("".join(parts), encoding="utf-8")
print("DONE")
