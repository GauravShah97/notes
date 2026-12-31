# Normalization and Denormalization
**Normalization** organizes data to reduce redundancy and improve data integrity. **Denormalization** adds redundant data back to improve read performance.

![One wide table split into customer and order tables](../../diagrams/normalization.svg)

# Why it exists
- A fact stored once cannot disagree with itself.
- Without it, changing one value means updating many rows, and some may be missed.

# Normal forms
| Form | Rule | Fix when broken |
|---|---|---|
| 1NF (First Normal Form) | Each column holds one value, with no repeating groups. | Move a list of phone numbers into its own rows. |
| 2NF | 1NF, and no column depends on only part of a composite key. | Move course name out of an enrollment table keyed by student and course. |
| 3NF | 2NF, and no column depends on another non-key column. | Move department name out of the employee table. |
| BCNF (Boyce-Codd Normal Form) | Every column that determines another is a candidate key. | Split the table on that dependency. |

# Denormalization techniques
- **Duplicated column**: copy the customer name into the orders table.
- **Precomputed value**: store the order total instead of adding up the items each time.
- **Summary table**: keep daily sales totals for reports.
- **Merged tables**: combine tables that are always read together.

# Comparison
| Aspect | Normalization | Denormalization |
|---|---|---|
| Goal | Reduce redundancy, ensure consistency | Improve read performance |
| Data redundancy | Minimal | Intentional and increased |
| Joins | More frequent and complex | Fewer joins needed |
| Writes | Faster | Slower, due to duplication |
| Reads | Slower, due to joins | Faster |

# When to denormalize
- Frequent complex joins are hurting performance.
- Data is read more often than written (read-heavy).
- You need to optimize for analytics or reporting.
- Query performance is more critical than storage space.

# Risks of denormalization
- **Data inconsistency**: a duplicated value changes in one table but not another.
- **Increased storage**: more disk space is used.
- **Maintenance overhead**: triggers or application code must keep data in sync.

# Related
- LLD: [Low-Level Design](../../../lld/html/foundations/Low-Level-Design.md)

> Remember: Normalize first. Denormalize only a measured, slow read.
