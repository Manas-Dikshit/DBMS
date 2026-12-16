# Unit 4 — Long Questions (Priority 2)

## Q1) What is a Query Tree? Explain its construction and optimization. (5–6 marks)
A **query tree** is a tree representation of a relational algebra expression. **Leaf nodes** are base relations; **internal nodes** are relational operators; the **root** produces the final result.  
**Construction:** Parse SQL into relational algebra, then build a tree (e.g., selections and joins as internal nodes).  
**Optimization:** Apply heuristics (push σ and π down, reorder joins) and/or cost-based rules to get an optimized tree, then choose physical operators for execution.

## Q2) Differentiate between Data Warehouse and Database. (5–6 marks)
| Database (OLTP) | Data Warehouse (OLAP) |
|---|---|
| Day-to-day transactions | Historical, integrated data for analysis |
| Current, detailed data | Summarized/multidimensional views |
| Many short read/write transactions | Few complex read-heavy queries |
| Normalized (often) | Often denormalized (star/snowflake) |
| Fast updates | Periodic loads (ETL) |

## Q3) Explain OLAP and its applications. (5–6 marks)
**OLAP (Online Analytical Processing)** enables interactive analysis of multidimensional data (data cubes) using operations like **roll-up, drill-down, slice, dice, pivot**.  
**Applications:** Sales analysis, business intelligence dashboards, trend analysis, financial reporting, marketing analysis.

## Q4) Explain Key-Value Store and Graph Database. (5–6 marks)
- **Key-Value Store:** NoSQL model storing data as `key → value` (simple lookup). Fast, scalable; values may be opaque or structured. Examples: Redis, Dynamo-style systems. Use cases: caching, sessions, simple lookups.
- **Graph Database:** Stores nodes (entities) and edges (relationships) with properties. Efficient for relationship-heavy queries (paths, traversals). Examples: Neo4j. Use cases: social networks, fraud detection, recommendations.

## Q5) Explain column-oriented databases. (5–6 marks)
**Column-oriented (columnar) databases** store data **by columns** rather than by rows. This benefits analytical queries that read a few columns over many rows (compression, I/O efficiency). Common in data warehouses/analytics (e.g., columnar stores in some systems). Trade-off: row-wise inserts/updates can be costlier than row stores.