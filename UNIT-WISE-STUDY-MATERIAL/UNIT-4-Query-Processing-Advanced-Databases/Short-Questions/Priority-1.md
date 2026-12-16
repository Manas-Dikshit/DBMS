# Unit 4 — Short Questions (Priority 1)

## 1) What is Query Optimization?
Query optimization is the process of choosing the most efficient execution plan for a database query among several equivalent alternatives. It applies algebraic transformations and estimates cost using statistics and heuristics so that disk I/O and CPU work are reduced while the query result stays the same.

## 2) What is a Query Tree?
A query tree is a tree form of a relational algebra expression used to represent how a query is evaluated. Leaf nodes are base relations or subexpressions, internal nodes are operations such as selection, projection, join, and the root produces the final result shown to the user.

## 3) What is Heuristic Query Optimization?
Heuristic query optimization rewrites a query tree using fixed rules that usually improve performance, such as pushing selections and projections down, combining cascaded operations, and avoiding unnecessary Cartesian products. It is fast and does not rely on detailed cost estimation, though the chosen plan may not always be the globally cheapest.

## 4) What is OLAP?
**OLAP (Online Analytical Processing)** supports interactive, multidimensional analysis of large datasets using operations like roll-up, drill-down, slice, and dice.

## 5) What is Data Warehouse?
A **data warehouse** is a centralized, integrated, subject-oriented, time-variant, non-volatile store of data used for reporting and analysis (supports OLAP/BI).

## 6) What is Big Data?
**Big Data** refers to extremely large and complex datasets that are difficult to process with traditional databases, typically characterized by high volume, velocity, variety, and related dimensions.

## 7) List the five Vs of Big Data.
Common **5 Vs**: **Volume**, **Velocity**, **Variety**, **Veracity**, **Variability** (definitions vary slightly by source but these are widely used). Variability means the data and its meaning change over time — formats, schemas and units may vary.

## 8) What is a Spatial Database?
A **spatial database** stores and queries data related to objects in space (geometric/location data), supporting spatial types and queries (e.g., distance, overlap, within region).

## 9) What is NoSQL?
**NoSQL** refers to non-relational database systems designed for flexible schemas, horizontal scalability, and specific data models (key-value, document, column-family, graph) often used in big-data/web applications.

## 10) What is a Key-Value Store?
A **key-value store** is a NoSQL database that stores data as pairs of keys and values, optimized for fast lookups by key (e.g., Redis).