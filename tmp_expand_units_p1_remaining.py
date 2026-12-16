import pathlib, re

base = pathlib.Path(r"DBMS-Complete-Question-Bank\UNIT-WISE-STUDY-MATERIAL")
p1_remaining = {
"UNIT-1-Database-Fundamentals-ER-Model": {
"Q2": "\n\n**Extra explanation:** A compact way to earn marks is to pair each file-system weakness with its DBMS remedy: duplication → centralized storage, inconsistency → controlled updates, no ad-hoc queries → SQL, no integrity → constraints, no recovery → logs/checkpoints, no concurrency control → transactions, and program dependence → schema abstraction.\n",
"Q3": "\n\n**Extra explanation:** In ER-to-relational conversion, the main choices are where to place foreign keys and when to create new tables. A weak entity always inherits the owner key into its own key; an `M:N` relationship always becomes a separate table; a `1:1` relationship may be represented by a foreign key, a merged table, or a separate table depending on participation.\n",
"Q4": "\n\n**Extra explanation:** To make the diagram exam-friendly, draw three horizontal bands: external views at the top, conceptual schema in the middle, and internal schema at the bottom, with mappings between adjacent levels. Add one arrow each way to show that changes at a lower level are hidden from the higher level.\n",
"Q5": "\n\n**Extra explanation:** Cardinality and participation are different: cardinality ratio states maximum relationship counts (1:1, 1:N, M:N), while participation states whether all entities must join the relationship. A double line means total participation, and a double rectangle/diamond signals weak entity/identifying relationship.\n",
},
"UNIT-2-Relational-Algebra-Normalization": {
"Q3": "\n\n**Extra explanation:** A useful MVD example is an employee with many skills and many projects. Storing every skill-project pair repeats both facts unnecessarily. Splitting into `EmpSkill` and `EmpProject` preserves exactly the same information with less redundancy.\n",
"Q4": "\n\n**Extra explanation:** When writing relational algebra, mention the degree of the result. Selection does not change attributes, projection reduces attributes, join combines attributes, and rename changes names. This helps verify that an expression is correct even before evaluating data.\n",
"Q5": "\n\n**Extra explanation:** SQL is declarative while relational algebra is procedural. For conversion, translate `WHERE` into selection, `SELECT` into projection, and joins into `⋈` conditions. For tuple calculus, use an existential quantifier for each joined table and keep only the requested attributes in the result tuple.\n",
},
"UNIT-3-Transaction-Management": {
"Q3": "\n\n**Extra explanation:** When drawing a precedence graph, place one node per transaction and add an edge for every conflicting ordered pair. A single cycle is enough to reject conflict serializability. If no cycle exists, a topological order gives an equivalent serial schedule.\n",
"Q4": "\n\n**Extra explanation:** Shared/exclusive locking is a multiple-mode locking scheme. It is superior to one-mode binary locking because it permits concurrent readers while still ensuring that a writer has exclusive access. Compatibility tables are very effective in exam answers.\n",
"Q5": "\n\n**Extra explanation:** For recovery answers, state what is written to disk before failure and whether undo/redo is needed. Deferred update mainly needs redo in some designs, immediate update needs undo and redo, and shadow paging switches page tables at commit.\n",
},
"UNIT-4-Query-Processing-Advanced-Databases": {
"Q3": "\n\n**Extra explanation:** For the five Vs, give one example each: volume (petabytes of logs), velocity (streaming clicks), variety (text, images, JSON), veracity (biased or noisy data), and value (useful predictions). This is safer than only listing the terms.\n",
"Q4": "\n\n**Extra explanation:** ISAM uses a static hierarchy of indexes and an overflow area. It is efficient mainly for files that are loaded once and rarely modified. Dynamic structures such as B+ trees are preferred when frequent inserts and deletes occur.\n",
"Q5": "\n\n**Extra explanation:** NoSQL answers should avoid saying that all NoSQL systems are inconsistent or schemaless in an absolute sense. Say that many systems trade strict relational features for flexible design and horizontal scale, and that consistency behavior varies by product and configuration.\n",
},
}
for u, mapping in p1_remaining.items():
    p = base/u/"Long-Questions"/"Priority-1.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    for q, extra in mapping.items():
        key = f"## {q})"
        if key not in s:
            print("MISSING", u, q)
            continue
        if extra.strip()[:50] in s:
            continue
        idx = s.find(key)
        m = re.search(r'^## Q', s[idx+5:], re.M)
        end = idx+5+m.start() if m else len(s)
        block = s[idx:end]
        s = s[:idx] + block.rstrip() + "\n" + extra + "\n" + s[end:]
    p.write_text(s, encoding="utf-8")
print("DONE")
