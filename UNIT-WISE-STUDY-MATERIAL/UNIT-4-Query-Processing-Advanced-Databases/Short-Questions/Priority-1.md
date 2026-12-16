# Unit 4 — Short Questions (Priority 1)

## 1) What is Query Optimization?
Query optimization is the process of choosing the most efficient execution plan for a database query among several equivalent alternatives. It applies algebraic transformations and estimates cost using statistics and heuristics so that disk I/O and CPU work are reduced while the query result stays the same.

## 2) What is a Query Tree?
A query tree is a tree form of a relational algebra expression used to represent how a query is evaluated. Leaf nodes are base relations or subexpressions, internal nodes are operations such as selection, projection, join, and the root produces the final result shown to the user.

## 3) What is Heuristic Query Optimization?
Heuristic query optimization rewrites a query tree using fixed rules that usually improve performance, such as pushing selections and projections down, combining cascaded operations, and avoiding unnecessary Cartesian products. It is fast and does not rely on detailed cost estimation, though the chosen plan may not always be the globally cheapest.

## 4) What is OLAP?
OLAP (Online Analytical Processing) supports interactive analysis of large, multidimensional datasets for decision support rather than routine transaction processing. Users apply operations such as roll-up, drill-down, slice, and dice to explore summaries and trends across dimensions like time, location, and product.

## 5) What is Data Warehouse?
A data warehouse is a centralized, integrated, subject-oriented, time-variant, and non-volatile collection of data gathered from multiple sources. It is designed for reporting and business intelligence, and data is usually loaded through ETL while remaining largely stable for analytical queries.

## 6) What is Big Data?
Big Data refers to datasets that are too large, fast, or varied for traditional database systems to store and process efficiently using conventional methods. It creates challenges in data storage, processing, analysis, and quality because information may arrive quickly and appear in structured, semi-structured, or unstructured forms.

## 7) List the five Vs of Big Data.
The common five Vs are Volume, Velocity, Variety, Veracity, and Variability. Volume is the amount of data, velocity is the speed of generation and processing, variety is the diversity of data formats, veracity is the trustworthiness of data, and variability means data and its meaning can change over time.

## 8) What is a Spatial Database?
A spatial database is a database system that stores and manages spatial or geographic data such as points, lines, polygons, and regions. It supports spatial data types and queries like distance, intersection, containment, and nearest-neighbour search, making it useful for GIS and location-based applications.

## 9) What is NoSQL?
NoSQL refers to non-relational database systems designed for flexible schemas, horizontal scaling, and high-performance access to large or distributed datasets. They provide models such as key-value, document, column-family, and graph, and often trade some strict relational features for scalability and availability.

## 10) What is a Key-Value Store?
A key-value store is a NoSQL database that stores data as pairs of a unique key and an associated value. It is optimized for very fast lookups, inserts, and deletes by key, and is commonly used for caching, sessions, configuration, and simple high-speed storage such as Redis-style systems.
