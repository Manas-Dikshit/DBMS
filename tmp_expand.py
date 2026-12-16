import pathlib, re

base = pathlib.Path(r"DBMS-Complete-Question-Bank\PREVIOUS-YEAR-QUESTIONS")
additions = {
    "2022": {
        "Q2(a)": "\n\n**Extra explanation:** In EER modelling, these two directions are complementary rather than contradictory. Generalization is useful when a designer first notices repeated attributes in several entity types and wants a cleaner conceptual model. Specialization is useful when a broad entity type has subgroups that need extra attributes or relationships. In examination answers, always name the superclass, list the subclasses, and state whether the hierarchy is disjoint/overlapping and total/partial; these details earn marking points.\n",
        "Q3(a)": "\n\n**Extra explanation:** A file-based system often requires each application program to understand record layout, file location, and field order. If a field changes, several programs may fail or silently read wrong data. In contrast, a DBMS keeps schema information in the catalog and applications ask for data by name through SQL, so storage changes can be hidden from users.\n",
        "Q3(b)": "\n\n**Extra explanation:** A neat way to remember the three tiers is: presentation tier shows data, application tier processes rules, and data tier stores data. This is related to, but not identical to, the three-schema architecture: external, conceptual, and internal schemas describe data abstraction, while the three-tier architecture describes system deployment layers.\n",
        "Q5(a)": "\n\n**Extra explanation:** A relation with redundant data suffers three common anomalies: insertion anomaly (cannot store a fact without an unrelated fact), deletion anomaly (losing a fact unintentionally), and modification anomaly (same fact must be changed in many rows). Normalization targets these anomalies by decomposing the relation into smaller relations, each describing one theme.\n",
        "Q5(b)": "\n\n**Extra explanation:** In the given FD set, `D→C` is redundant because `D→A` gives `A`, then `A→B` gives `B`, and with `A,B` available `AB→C` derives `C`. This is why the final minimal cover contains `D→A` and `D→E` but not `D→C`. Always verify minimal cover with closure tests: reduce RHS to one attribute, remove extraneous LHS attributes, then remove redundant FDs.\n",
        "Q6(a)": "\n\n**Extra explanation:** Concurrency problems occur because transactions are interleaved at the operation level. A proper schedule must preserve the effect of some serial execution. Locking, timestamp ordering, or optimistic control prevents a transaction from overwriting or reading values that another transaction has not finished processing.\n",
        "Q6(b)": "\n\n**Extra explanation:** The calculation assumes unspanned fixed-length records, so a record cannot cross a block boundary. If variable-length records or spanning were allowed, the blocking factor calculation would change. In exams, state this assumption explicitly before computing records per block.\n",
        "Q7(a)": "\n\n**Extra explanation:** ISAM is static; inserts go to an overflow area and heavy overflow can reduce efficiency. B+ trees are dynamic alternatives that rebalance automatically. In exam answers, highlight that ISAM improves access because the index narrows the search to one block instead of scanning the whole file.\n",
        "Q7(b)": "\n\n**Extra explanation:** For 2PL, write down each transaction's lock/unlock sequence separately. If a transaction acquires any lock after its first unlock, it violates 2PL. For deadlock, check whether one transaction waits for a lock held by another that is itself waiting in a cycle; no cycle means no deadlock.\n",
        "Q8(a)": "\n\n**Extra explanation:** Another way to describe optimizer components is: parser checks syntax, translator produces relational algebra, optimizer applies transformations and cost estimates, and executor runs the chosen physical operators. The catalog supplies table cardinality, available indexes, and selectivity information used in costing.\n",
        "Q8(b)": "\n\n**Extra explanation:** ETL is central to warehousing: Extract pulls data from source systems, Transform cleans and standardizes it, and Load stores it in the warehouse. Operational databases focus on current transactions, whereas warehouses focus on integrated historical data for decision support.\n",
        "Q9(b)": "\n\n**Extra explanation:** NoSQL systems are not a single product or model. Key-value, document, column-family, and graph stores solve different problems. The common design goal is scalability and flexibility for data that does not fit neatly into a fixed relational schema or extremely large distributed workload.\n",
    },
    "2023": {
        "Q2(a)": "\n\n**Extra explanation:** Data independence is the main purpose of separating schema levels. If storage changes but conceptual schema stays, physical data independence protects application programs. If the logical design changes but external schemas can remain stable, logical data independence protects user views.\n",
        "Q2(b)": "\n\n**Extra explanation:** Mapping is not always one-to-one because ER/EER can express semantic ideas directly, while the relational model represents everything through relations and keys. For example, an `n`-ary relationship becomes a new relation with participant keys; subclass hierarchies may become several tables or one table depending on completeness and disjointness.\n",
        "Q3(a)": "\n\n**Extra explanation:** ER terminology should be used carefully: an entity type is a schema-level description, an entity is an instance, and an entity set is a collection of instances of that type. Likewise, a relationship type describes an association, while a relationship instance connects particular entities.\n",
        "Q3(b)": "\n\n**Extra explanation:** In practical systems, a browser is in the presentation tier, application server code is in the application tier, and a database server such as Oracle, SQL Server, or PostgreSQL is in the data tier. This separation supports security because clients cannot directly manipulate storage.\n",
        "Q4(a)": "\n\n**Extra explanation:** While decomposing, always check whether the decomposition is lossless and, if required, dependency preserving. Lossless join ensures no spurious tuples appear after rejoining; dependency preservation ensures constraints can be checked without expensive joins.\n",
        "Q4(b)": "\n\n**Extra explanation:** Relational algebra is procedural because the user or optimizer states an order of operations. SQL is declarative: the user states the result condition, and the DBMS chooses the operation order. Relations remain relations after every operator, which is called the closure property.\n",
        "Q5(a)": "\n\n**Extra explanation:** To compute candidate keys quickly, start with attributes that do not appear on the right side of any FD, because they must be part of every key. Then compute closures by repeatedly applying FDs until no new attribute is added.\n",
        "Q5(b)": "\n\n**Extra explanation:** The redundant `D→C` is removed only after `D→C` is derived from `D→A`, `A→B`, and `AB→C`. If the order of steps changes, the final equivalent minimal cover should still have the same closure as the original FD set.\n",
        "Q6(a)": "\n\n**Extra explanation:** Logs are central to recovery: undo entries help remove uncommitted changes, while redo entries reapply committed changes after a crash. Checkpoints reduce the amount of log that must be scanned during restart.\n",
        "Q6(b)": "\n\n**Extra explanation:** Notice that `Pr` is not needed for a primary index calculation because a primary index points to data blocks, not directly to records. A secondary dense index pointing to records would use record pointers instead.\n",
        "Q7(a)": "\n\n**Extra explanation:** Dense indexes contain an entry for every search-key value, while sparse indexes contain one entry per data block. ISAM belongs to the indexed-sequential family and is most useful when the file is relatively stable after initial loading.\n",
        "Q7(b)": "\n\n**Extra explanation:** A transaction that releases a lock and later requests another lock is outside the shrinking phase rules of 2PL. Deadlock analysis is separate: a transaction may follow 2PL and still deadlock, because 2PL does not prevent circular waiting.\n",
        "Q8(a)": "\n\n**Extra explanation:** The optimizer uses the catalog for relation sizes, attribute statistics, and index availability. A heuristic optimizer applies rules quickly; a cost-based optimizer compares estimated costs of several candidate plans.\n",
        "Q8(b)": "\n\n**Extra explanation:** In a key-value store, the value is usually retrieved by exact key lookup and the system does not understand the value's inner structure. In a graph store, relationships are stored explicitly, so path queries such as friends-of-friends are efficient compared with repeated relational joins.\n",
    },
    "2024": {
        "Q2(a)": "\n\n**Extra explanation:** In hand-drawn answers, state four membership cases explicitly: disjoint + total, disjoint + partial, overlapping + total, and overlapping + partial. This demonstrates that the constraints are understood, not merely defined.\n",
        "Q2(b)": "\n\n**Extra explanation:** The file approach may look simpler for one small program, but it becomes costly when many users and applications share the same data. Centralized metadata and controlled access in DBMS outweigh that small initial simplicity in almost every academic answer.\n",
        "Q3(a)": "\n\n**Extra explanation:** Constraints can be declarative, written as part of the schema, or procedural, implemented by triggers/routines. Declarative constraints are usually preferred because the DBMS can enforce them consistently for all applications.\n",
        "Q3(b)": "\n\n**Extra explanation:** A double rectangle denotes a weak entity, a double diamond denotes an identifying relationship, a double ellipse denotes a multivalued attribute, and a dashed ellipse denotes a derived attribute. A double line on a relationship edge often denotes total participation.\n",
        "Q4(a)": "\n\n**Extra explanation:** `WHERE` is evaluated before `GROUP BY`, while `HAVING` is evaluated after grouping. This ordering is a common examination distinction and should be stated when explaining the clauses.\n",
        "Q4(b)": "\n\n**Extra explanation:** During decomposition, use attribute closures to test which relation each FD belongs to. If an FD's determinant and dependent both appear inside one decomposed relation, that relation enforces it locally and dependency preservation is improved.\n",
        "Q5(a)": "\n\n**Extra explanation:** Armstrong's axioms are sound and complete: sound means they never derive an invalid FD, and complete means they can derive every FD implied by the given set. Derived rules such as union and decomposition make manual closure calculations shorter.\n",
        "Q5(b)": "\n\n**Extra explanation:** The difference between 4NF and PJNF/5NF is often tested. 4NF handles independent multivalued facts; 5NF handles cyclic join dependencies among three or more relations that are not implied by keys.\n",
        "Q6(a)": "\n\n**Extra explanation:** Recovery algorithms differ in when they write to disk and whether undo or redo is needed. Deferred update delays writes until commit, immediate update may write early, and shadow paging switches page tables at commit instead of undoing pages.\n",
        "Q6(b)": "\n\n**Extra explanation:** When schedule text is faint, state the method first rather than guessing operation subscripts. This preserves marks because the examiner can see the correct serializability test even if transcription is imperfect.\n",
        "Q7(a)": "\n\n**Extra explanation:** A strict schedule prevents a transaction from reading or writing an item until the previous writer has committed or aborted. It is stronger than a recoverable schedule and simplifies rollback after failure.\n",
        "Q7(b)": "\n\n**Extra explanation:** Conservative 2PL is deadlock-free because it obtains all required locks before execution, but it may lock items never used. Rigorous 2PL is easiest to reason about for recovery because no lock is released until transaction end.\n",
        "Q8(a)": "\n\n**Extra explanation:** The most valuable heuristic here is selection pushdown: filtering `PROJECT` by location before joining prevents unrelated project rows from entering later joins. Projection pushdown then keeps only attributes needed by the final result.\n",
        "Q8(b)": "\n\n**Extra explanation:** Time-variant does not mean real-time updatable; it means data is stored with a time perspective so trends can be studied. Non-volatile means once data is loaded, it is mainly read rather than updated like operational records.\n",
        "Q9(a)": "\n\n**Extra explanation:** Volume, velocity, and variety are the classic three Vs; veracity and value are widely added in modern definitions. The five-V answer is safest for university exams because it covers data quality and usefulness as well as size, speed, and format.\n",
        "Q9(b)": "\n\n**Extra explanation:** The parser produces an internal representation, the optimizer rewrites and costs alternatives, and the execution engine performs scans/joins/sorts. The catalog supplies statistics at every optimization step.\n",
    },
    "2025": {
        "Q2(b)": "\n\n**Extra explanation:** For a 1:1 relationship, participation decides where the foreign key belongs. For an n-ary relationship, all participating keys usually form the composite key. For a weak entity, the owner key plus partial key forms the key. These three patterns are frequently asked as short numerical or diagram-based problems.\n",
        "Q3(a)": "\n\n**Extra explanation:** DBMS centralization also improves administration: a DBA can manage users, storage, backups, and performance from one place. In a file system, these tasks are distributed across independent applications and are easy to neglect.\n",
        "Q4(a)": "\n\n**Extra explanation:** When converting SQL to relational algebra or calculus, first name each table and rename attributes if the same names appear in multiple relations. This avoids ambiguity in join and selection predicates and is considered good examination practice.\n",
        "Q4(b)": "\n\n**Extra explanation:** Group-by is especially important because it changes the level of detail: raw tuples become groups, each described by grouping attributes and aggregate values. In SQL this is written with `GROUP BY`; in relational algebra it is usually represented by the aggregation operator.\n",
        "Q5(a)": "\n\n**Extra explanation:** 4NF decomposition is based on independence, not on a single-value rule. If two multivalued facts are stored in one table, their Cartesian product causes repeated pairs. Splitting the facts into separate tables removes that repetition while preserving the information.\n",
        "Q5(b)": "\n\n**Extra explanation:** Always state the definition before calculation: `X→Y` means tuples agreeing on X must agree on Y. Then show the three minimal-cover stages clearly, because marks are often awarded for the procedure even if one closure step has a minor slip.\n",
        "Q6(a)": "\n\n**Extra explanation:** Atomicity and durability are mainly supported by recovery management, while isolation is mainly supported by concurrency control. Consistency depends on both correct application logic and enforced database constraints.\n",
        "Q6(b)": "\n\n**Extra explanation:** Binary locking treats every access as exclusive, so two readers cannot proceed together. Shared/exclusive locking allows concurrent readers while preserving one-writer-at-a-time safety, which is why it gives better concurrency than binary locking.\n",
        "Q7(a)": "\n\n**Extra explanation:** Serializability is the correctness target, but recoverability is also needed: if a transaction reads uncommitted data, commit order must not cause incorrect rollback. Strict and rigorous protocols are popular because they simplify these recovery rules.\n",
        "Q8(a)": "\n\n**Extra explanation:** Heuristic optimization does not guarantee the globally cheapest plan, but it is fast and often effective. Cost-based optimization can compare alternatives more carefully using selectivity estimates and index information.\n",
        "Q8(b)": "\n\n**Extra explanation:** Relational systems remain preferable when strong transactions, complex joins, and mature SQL tooling are required. Big Data platforms are chosen when data volume, variety, and speed dominate the design requirements.\n",
        "Q9(a)": "\n\n**Extra explanation:** In a query tree, leaves are stored relations and internal nodes are algebraic operators. Heuristics rewrite this tree by moving selections and projections downward; the root still returns exactly the same result as the original tree.\n",
        "Q9(b)": "\n\n**Extra explanation:** Document databases are convenient when records have nested or changing fields, while graph databases are convenient when the relationships themselves are as important as the objects. Choosing the wrong model can turn simple relationship queries into expensive joins.\n",
    },
}

for year, mapping in additions.items():
    p = base / year / "Long-Questions.md"
    s = p.read_text(encoding="utf-8", errors="replace")
    for q, extra in mapping.items():
        key = f"### {q}"
        if key not in s:
            print("MISSING", year, q)
            continue
        if extra.strip()[:50] in s:
            continue
        idx = s.find(key)
        # find next ### heading
        import re
        m = re.search(r'^### ', s[idx+5:], re.M)
        end = idx+5+m.start() if m else len(s)
        block = s[idx:end]
        # insert at end before separator line
        marker = "\n---\n"
        if marker in block:
            insert_at = block.rfind(marker)
            newblock = block[:insert_at] + "\n" + extra + block[insert_at:]
        else:
            newblock = block + "\n" + extra
        s = s[:idx] + newblock + s[end:]
    p.write_text(s, encoding="utf-8")
    print("EXPANDED", year)
