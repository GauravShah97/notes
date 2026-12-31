# Keys
In SQL, **keys** are critical for uniquely identifying records and establishing relationships between tables.

![A primary key in one table referenced by a foreign key in another](../../diagrams/keys.svg)

# Why they exist
- Every row can be found and changed without ambiguity.
- Links between tables can be checked by the database (**referential integrity**).

# Types of keys
| Key | What it is | Example |
|---|---|---|
| **Primary key** | Uniquely identifies each record. One per table, never NULL. | `StudentID` |
| **Composite key** | A key made of two or more columns, used when one column is not enough. | `StudentID` with `CourseID` |
| **Candidate key** | Any minimal set of columns that could be the primary key. Cannot be NULL. | `UserID`, `Email`, `Username` |
| **Alternate key** | A candidate key that was not chosen as the primary key. | `Email`, `Username` |
| **Foreign key** | Links to a primary or unique key, usually in another table. | `Orders.CustomerID` |
| **Super key** | Any combination of columns that identifies a row, even with extra columns. | `StudentID` with `Name` |
| **Unique key** | Keeps values unique, but can contain NULL. | `NationalID` |
| **Surrogate key** | A system-generated ID with no business meaning. | `AUTO_INCREMENT` ID |

# In SQL
```sql
CREATE TABLE Users (
    UserID INT AUTO_INCREMENT PRIMARY KEY,      -- surrogate and primary key
    Email VARCHAR(100) NOT NULL UNIQUE,         -- alternate key
    Username VARCHAR(50) NOT NULL UNIQUE        -- alternate key
);

CREATE TABLE Enrollments (
    StudentID INT,
    CourseID INT,
    PRIMARY KEY (StudentID, CourseID)           -- composite key
);

CREATE TABLE Orders (
    OrderID INT PRIMARY KEY,
    CustomerID INT,
    FOREIGN KEY (CustomerID) REFERENCES Users(UserID)
);
```

# Uniqueness and NULL
| Key | Unique | NULL allowed |
|---|---|---|
| Primary, candidate, alternate, surrogate | Yes | No |
| Unique | Yes | Yes |
| Foreign | No | Yes |

# Design points to know
- **Surrogate or natural**: prefer a surrogate primary key when business values can change.
- **Unique and NULL**: MySQL, PostgreSQL and Oracle allow many NULL values in a single UNIQUE column; SQL Server allows only one.
- **Index foreign keys**: joins and deletes on the parent table use them. MySQL creates this index for you.

# Related
- LLD: [Low-Level Design](../../../lld/html/foundations/Low-Level-Design.md)

> Remember: Every candidate key is a super key, but a super key with extra columns is not a candidate key.
