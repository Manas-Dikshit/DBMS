# Unit 4 — Long Questions (Priority 1)

## Q1) What is Query Optimization? Explain its components and functions with a suitable diagram. (5–8 marks)

### Introduction
A SQL query can be executed by many equivalent plans with very different costs. **Query optimization** selects a low-cost plan while preserving the query result.

### Definition
Query optimization is the process of translating a query into equivalent forms and choosing an execution plan with minimal estimated cost (I/O, CPU, memory).

### Components and functions
- **Parser:** checks syntax and produces parse tree.
- **Translator:** validates schema and produces relational algebra/query tree.
- **Optimizer:** applies heuristics, generates alternative plans, estimates cost using catalog statistics, and selects the best plan.
- **Catalog/statistics:** provides table sizes, indexes, histograms/selectivity.
- **Execution engine:** performs scans, joins, sorts, and aggregates for the chosen plan.

```mermaid
flowchart LR
    A[SQL Query] --> B[Parser]
    B --> C[Translator]
    C --> D[Initial Query Tree]
    D --> E[Optimizer<br/>Heuristics + Cost Model]
    F[(Catalog / Stats)] --> E
    E --> G[Chosen Execution Plan]
    G --> H[Execution Engine]
    H --> I[Result]
```

### Conclusion
Optimization is essential because equivalent logical forms can differ widely in performance; catalog-driven plan selection improves response time and resource use.

**Extra explanation:** Cost is usually dominated by disk I/O in traditional DBMS textbooks, but CPU and memory matter too. Catalog statistics such as tuple counts, histograms, and index availability guide cost estimates. A good answer distinguishes logical plan generation from physical operator choice.

---

## Q2) Explain heuristic-based query optimization with a suitable example and query tree. (5–8 marks)

### Introduction
Heuristic optimization uses fixed rules rather than exhaustive cost comparison to improve a query tree quickly.

### Common heuristics
1. Push selections down as early as possible.
2. Push projections down while retaining attributes needed later.
3. Combine cascaded selections/projections.
4. Avoid Cartesian products when join conditions exist.
5. Compute smaller intermediate results first where possible.

### Example
SQL idea: names of students in CS department.

Initial tree: \( \pi_{Name}(\sigma_{Dept='CS'}(Student \bowtie Enroll)) \) if the filter on Student is intended.  
Heuristic rewrite: \( \pi_{Name}((\sigma_{Dept='CS'}(Student)) \bowtie Enroll) \) — filtering Student before join reduces the number of tuples entering the join.

```
              π_Name
                |
               ⋈
              / \
 σ_{Dept='CS'}   Enroll
      |
   Student
```

### Conclusion
Selection and projection pushdown reduce intermediate relation sizes, making execution faster without changing the final result.

**Extra explanation:** In a query tree, moving selection below a join is valid when the selection refers only to attributes of one side and does not depend on the join result. Projection pushdown must keep every attribute needed by later joins, selections, and the final output.

---

## Q3) What is Big Data? Explain the five Vs of Big Data and compare it with relational databases. (5–8 marks)

### Big Data
Big Data refers to datasets whose size, speed of generation, and variety exceed the practical capacity of traditional relational systems, requiring distributed storage and processing.

### Five Vs
1. **Volume:** huge amount of data (TB–PB).
2. **Velocity:** fast generation and processing needs (streams, logs).
3. **Variety:** structured, semi-structured, and unstructured data.
4. **Veracity:** quality, trustworthiness, and uncertainty of data.
5. **Variability:** data changes over time — formats, schemas and meanings may vary (e.g., evolving fields or units).

### Comparison with relational databases
| Aspect | Big Data systems | Relational databases |
|---|---|---|
| Scale | Distributed, horizontal | Often vertical Traditionally |
| Schema | Flexible/schema-on-read | Fixed/schema-on-write |
| Data types | Structured + semi/unstructured | Mostly structured |
| Consistency | Often eventual/tunable | Strong ACID traditional |
| Workload | Analytics and streaming | OLTP and SQL reporting |

### Conclusion
Big Data extends beyond traditional RDBMS scale and variety; the five Vs summarize its defining challenges.

**Extra explanation:** For the five Vs, give one example each: volume (petabytes of logs), velocity (streaming clicks), variety (text, images, JSON), veracity (biased or noisy data), and variability (changing field names or units over time). This is safer than only listing the terms.

---

## Q4) Explain ISAM and how indexing improves record retrieval. (5–8 marks)

### ISAM
**Indexed Sequential Access Method (ISAM)** stores records in key order and builds a static multi-level index (main index, track/cylinder indexes, etc.). It also has an overflow area for later insertions.

### Working
To find a key, search the top index to narrow to a lower-level index, then to a data block, and finally search within that block. This avoids scanning every record/block.

### Benefits
- Fast equality and range retrieval by key.
- Supports both sequential processing in key order and indexed direct access.
- Simple structure suitable for mostly static files.

### Limitations
- Static index; many inserts cause overflow chains and performance degradation.
- B+ trees are dynamic alternatives for frequently updated files.

### Conclusion
ISAM improves efficiency by reducing the search space from the whole file to one index path and then one data block.

**Extra explanation:** ISAM uses a static hierarchy of indexes and an overflow area. It is efficient mainly for files that are loaded once and rarely modified. Dynamic structures such as B+ trees are preferred when frequent inserts and deletes occur.

---

## Q5) Explain NoSQL databases and compare them with relational databases. Explain document and graph databases. (5–8 marks)

### NoSQL
NoSQL databases are non-relational stores built for flexible schemas, horizontal scaling, and diverse data models. Some trade strict ACID guarantees for availability or performance, though consistency behavior varies by product.

### Comparison
| Aspect | NoSQL | Relational |
|---|---|---|
| Schema | Flexible/dynamic | Fixed tables |
| Scaling | Horizontal/distributed | Traditional vertical |
| Joins | Often avoided or model-specific | SQL joins natural |
| Consistency | Often tunable/eventual | Strong ACID traditional |
| Best for | Web scale, big data, flexible records | Structured OLTP and complex queries |

### Document database
Stores self-describing documents, often JSON/BSON, with nested structures. Example: MongoDB document with fields `name`, `address`, `skills[]`. Good for content/catalogs with varying fields.

### Graph database
Stores nodes, edges (relationships), and properties. Traversals are efficient for connected data. Example: `(Person)-[:FRIEND_OF]->(Person)`; used in social networks, recommendations, and fraud detection.

### Conclusion
NoSQL is a family of models rather than one technology; document stores fit nested flexible records, and graph stores fit relationship-heavy data.

**Extra explanation:** NoSQL answers should avoid saying that all NoSQL systems are inconsistent or schemaless in an absolute sense. Say that many systems trade strict relational features for flexible design and horizontal scale, and that consistency behavior varies by product and configuration.
