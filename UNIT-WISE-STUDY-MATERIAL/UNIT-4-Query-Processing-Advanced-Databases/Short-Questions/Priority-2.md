# Unit 4 — Short Questions (Priority 2)

## 1) What is ISAM?
**ISAM (Indexed Sequential Access Method)** is an indexing/file organization method where records are stored in key order and accessed via a hierarchical index structure, allowing sequential and indexed access. (Often contrasted with dynamic structures like B+ trees.)

## 2) What is a Column Database?
A **column database** (columnar store) stores table data column-wise, improving performance for analytic queries that scan few columns and enabling better compression.

## 3) What is a Graph Database?
A **graph database** uses nodes, edges, and properties to represent and query highly connected data efficiently (relationships are first-class).

## 4) What is a Document Database?
A **document database** stores data as documents (e.g., JSON/BSON) with flexible schemas, queried by document fields (e.g., MongoDB).

## 5) What is a Data Mart?
A **data mart** is a subset of a data warehouse focused on a specific business area (departmental), providing faster access to relevant analytical data.

## 6) What is a Data Cube?
A **data cube** is a multidimensional representation of data that allows analysis across dimensions (e.g., time, location, product) with measures (e.g., sales).

## 7) What is Physical Database Tuning?
**Physical database tuning** involves adjusting physical design and parameters (indexes, partitioning, storage layout, buffer sizes, file placement) to improve performance without changing logical schema.