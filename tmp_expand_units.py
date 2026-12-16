import pathlib, re

base = pathlib.Path(r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL")
additions = {
    "UNIT-1-Database-Fundamentals-ER-Model": {
        "long1": "\n\n**Extra explanation:** When answering this in an exam, clearly label the higher-level type as the **superclass** and the lower-level types as **subclasses**. Then state whether the hierarchy is disjoint or overlapping and total or partial. The category/union example should use superclasses of different kinds (for example, person, company, and bank); otherwise it becomes ordinary specialization.\n",
        "long2": "\n\n**Extra explanation:** A compact way to earn marks is to pair each file-system weakness with its DBMS remedy: duplication → centralized storage, inconsistency → controlled updates, no ad-hoc queries → SQL, no integrity → constraints, no recovery → logs/checkpoints, no concurrency control → transactions, and program dependence → schema abstraction.\n",
        "long3": "\n\n**Extra explanation:** In ER-to-relational conversion, the main choices are where to place foreign keys and when to create new tables. A weak entity always inherits the owner key into its own key; an `M:N` relationship always becomes a separate table; a `1:1` relationship may be represented by a foreign key, a merged table, or a separate table depending on participation.\n",
        "long4": "\n\n**Extra explanation:** To make the diagram exam-friendly, draw three horizontal bands: external views at the top, conceptual schema in the middle, and internal schema at the bottom, with mappings between adjacent levels. Add one arrow each way to show that changes at a lower level are hidden from the higher level.\n",
        "long5": "\n\n**Extra explanation:** Cardinology and participation are different: cardinality ratio states maximum relationship counts (1:1, 1:N, M:N), while participation states whether all entities must join the relationship. A double line means total participation, and a double rectangle/diamond signals weak entity/identifying relationship.\n",
    },
    "UNIT-2-Relational-Algebra-Normalization": {
        "long1": "\n\n**Extra explanation:** In numerical FD questions, present each step with a short reason. Examiners award marks for algorithm and verification, not just the final cover. After finding candidate keys, recheck the answer by computing closure of the proposed key and of every proper subset.\n",
        "long2": "\n\n**Extra explanation:** To justify each normal form, name the violating dependency: partial dependency for 2NF, transitive dependency for 3NF, and a non-superkey determinant for BCNF. Then decompose and show that the new relations satisfy the target normal form.\n",
        "long3": "\n\n**Extra explanation:** A useful MVD example is an employee with many skills and many projects. Storing every skill-project pair repeats both facts unnecessarily. Splitting into `EmpSkill` and `EmpProject` preserves exactly the same information with less redundancy.\n",
        "long4": "\n\n**Extra explanation:** When writing relational algebra, mention the degree of the result. Selection does not change attributes, projection reduces attributes, join combines attributes, and rename changes names. This helps verify that an expression is correct even before evaluating data.\n",
        "long5": "\n\n**Extra explanation:** SQL is declarative while relational algebra is procedural. For conversion, translate `WHERE` into selection, `SELECT` into projection, and joins into `⋈` conditions. For tuple calculus, use an existential quantifier for each joined table and keep only the requested attributes in the result tuple.\n",
    },
    "UNIT-3-Transaction-Management": {
        "long1": "\n\n**Extra explanation:** ACID properties are often tested with a banking example. Use one transfer operation to explain all four: atomicity prevents half-transfer, consistency preserves balances, isolation hides intermediate states, and durability preserves the committed result after a crash.\n",
        "long2": "\n\n**Extra explanation:** In 2PL answers, always distinguish what is guaranteed and what is not. Basic 2PL guarantees conflict serializability but may deadlock. Strict and rigorous 2PL improve recovery behavior; conservative 2PL reduces deadlock risk but needs advanced knowledge of all accessed items.\n",
        "long3": "\n\n**Extra explanation:** When drawing a precedence graph, place one node per transaction and add an edge for every conflicting ordered pair. A single cycle is enough to reject conflict serializability. If no cycle exists, a topological order gives an equivalent serial schedule.\n",
        "long4": "\n\n**Extra explanation:** Shared/exclusive locking is a multiple-mode locking scheme. It is superior to one-mode binary locking because it permits concurrent readers while still ensuring that a writer has exclusive access. Compatibility tables are very effective in exam answers.\n",
        "long5": "\n\n**Extra explanation:** For recovery answers, state what is written to disk before failure and whether undo/redo is necessary. Deferred update mainly needs redo in some designs, immediate update needs undo and redo, and shadow paging switches page tables at commit.\n",
    },
    "UNIT-4-Query-Processing-Advanced-Databases": {
        "long1": "\n\n**Extra explanation:** Cost is usually dominated by disk I/O in traditional DBMS textbooks, but CPU and memory matter too. Catalog statistics such as tuple counts, histograms, and index availability guide cost estimates. A good answer distinguishes logical plan generation from physical operator choice.\n",
        "long2": "\n\n**Extra explanation:** In a query tree, moving selection below a join is valid when the selection refers only to attributes of one side and does not depend on the join result. Projection pushdown must keep every attribute needed by later joins, selections, and the final output.\n",
        "long3": "\n\n**Extra explanation:** For the five Vs, give one example each: volume (petabytes of logs), velocity (streaming clicks), variety (text, images, JSON), veracity (biased or noisy data), and value (useful predictions). This is safer than only listing the terms.\n",
        "long4": "\n\n**Extra explanation:** ISAM uses a static hierarchy of indexes and an overflow area. It is efficient mainly for files that are loaded once and rarely modified. Dynamic structures such as B+ trees are preferred when frequent inserts and deletes occur.\n",
        "long5": "\n\n**Extra explanation:** NoSQL answers should avoid saying that all NoSQL systems are inconsistent or schemaless in an absolute sense. Say that many systems trade strict relational features for flexible design and horizontal scale, and that consistency behavior varies by product and configuration.\n",
    },
}

for unit, qmap in additions.items():
    for priority in ["Priority-1.md", "Priority-2.md"]:
        # assign first half to P1, second half to P2
        pass

# P1 maps by question order in each file
p1map = {u: list(m.values())[:5] for u,m in additions.items()}
p2map = {u: list(m.values())[5:] for u,m in additions.items()}

for u, extras in p1map.items():
    p = base/u/"Long-Questions"/"Priority-1.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    # split by ## Q
    parts = re.split(r'(?=^## Q)', s, flags=re.M)
    for i, extra in enumerate(extras):
        if i+1 >= len(parts): break
        if extra.strip()[:50] in parts[i+1]: continue
        parts[i+1] = parts[i+1].rstrip() + "\n" + extra + "\n"
    p.write_text("".join(parts), encoding="utf-8")

for u, extras in p2map.items():
    p = base/u/"Long-Questions"/"Priority-2.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    parts = re.split(r'(?=^## Q)', s, flags=re.M)
    for i, extra in enumerate(extras):
        if i+1 >= len(parts): break
        if extra.strip()[:50] in parts[i+1]: continue
        parts[i+1] = parts[i+1].rstrip() + "\n" + extra + "\n"
    p.write_text("".join(parts), encoding="utf-8")

print("DONE")
