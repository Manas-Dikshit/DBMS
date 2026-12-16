# Unit 4 — Short Questions (Priority 2)

## 1) What is ISAM?
ISAM (Indexed Sequential Access Method) is an indexing and file organization method in which records are stored in key order and accessed through a static hierarchical index structure. It supports both sequential access by key and direct indexed access to data blocks, while insertions are handled through an overflow area. It is often compared with dynamic index structures such as B+ trees, which are better for frequent updates.

## 2) What is a Column Database?
A column database, also called a columnar store, keeps data of each column together on disk instead of storing entire rows consecutively. This design improves performance for analytical queries that read only a few columns and allows better compression because column values are similar in type. It is commonly used in data warehouses and OLAP systems.

## 3) What is a Graph Database?
A graph database represents data using nodes, edges, and properties, making relationships a first-class part of the model. It is designed to efficiently store and query highly connected data such as social networks, recommendations, and fraud detection graphs. Traversal operations like shortest paths and friend-of-friend queries are usually faster than in many relational join-heavy designs.

## 4) What is a Document Database?
A document database stores data as documents, often in JSON or BSON format, with a flexible schema that can vary from record to record. Each document can contain nested fields and arrays, making it convenient for semi-structured data and application objects. Documents are typically queried by fields or embedded attributes, as in MongoDB.

## 5) What is a Data Mart?
A data mart is a focused subset of a data warehouse that serves the analytical needs of a specific business area such as sales, finance, or marketing. It contains only relevant data for that department, which can make queries faster and reporting easier to manage. Data marts may be loaded from a central warehouse or built directly from operational sources.

## 6) What is a Data Cube?
A data cube is a multidimensional model used in OLAP to analyse data across multiple dimensions such as time, location, and product, with numeric measures like sales or profit. It supports operations such as roll-up, drill-down, slice, and dice to summarise or examine data at different levels of detail. Although physically stored as tables, it is logically viewed as a cube.

## 7) What is Physical Database Tuning?
Physical database tuning is the process of adjusting the physical design and system parameters of a database to improve performance without changing the logical schema. Common actions include creating or dropping indexes, partitioning tables, improving storage layout, choosing file placement, and tuning buffer or memory settings. These changes are based on workload patterns and performance measurements.