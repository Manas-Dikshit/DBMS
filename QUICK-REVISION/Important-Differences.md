# Important Differences (Quick Tables)

## DBMS vs Traditional File System
| Traditional File System | DBMS |
|---|---|
| Data redundancy common | Reduced redundancy |
| Inconsistency likely | Better consistency control |
| Hard to enforce integrity | Constraints enforced |
| Poor concurrency control | Concurrency control + transactions |
| Limited security | Authorization, views, privileges |
| No easy recovery | Backup and recovery |

## Strong Entity vs Weak Entity
| Strong | Weak |
|---|---|
| Own primary key | No full key alone |
| Independent existence | Depends on owner |
| Rectangle | Double rectangle (notation) |

## Logical vs Physical Data Independence
| Logical | Physical |
|---|---|
| Conceptual schema changes | Storage/index changes |
| Harder to achieve | Easier to achieve |
| Affects external views possibly | Hidden from conceptual level |

## FD vs MVD
| FD (X→Y) | MVD (X↠Y) |
|---|---|
| Single-valued determination | Set-valued independence |
| Basis of 2NF/3NF/BCNF | Basis of 4NF |

## 3NF vs BCNF
| 3NF | BCNF |
|---|---|
| Allows some FDs where LHS not superkey if RHS prime | Every non-trivial FD needs LHS superkey |
| Usually preserves dependencies | May not preserve all dependencies |

## Serial vs Non-Serial Schedule
| Serial | Non-Serial |
|---|---|
| No interleaving | Interleaved operations |
| Always correct | Needs control for correctness |

## Shared Lock vs Exclusive Lock
| Shared (S) | Exclusive (X) |
|---|---|
| Read only | Read + write |
| Many allowed | Only one allowed |

## Deferred Update vs Immediate Update
| Deferred | Immediate |
|---|---|
| Updates applied after commit (from log) | Updates may be applied before commit; undo needed |
| No undo for uncommitted in that sense | Needs undo and redo logging |

## SQL Database vs NoSQL Database
| SQL (Relational) | NoSQL |
|---|---|
| Fixed schema (typically) | Flexible schema |
| ACID focus (traditional) | Often BASE/eventual in some systems |
| Vertical scaling common historically | Horizontal scaling common |
| Joins, SQL | Model-specific queries/APIs |

## OLTP vs OLAP
| OLTP | OLAP |
|---|---|
| Transaction processing | Analytical processing |
| Current data, many writes | Historical data, mostly reads |
| Normalized | Star/snowflake, denormalized |