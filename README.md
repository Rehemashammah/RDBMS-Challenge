# Mini Relational Database Management System

## Overview

This project implements a simplified relational database management system (RDBMS) from scratch.
It supports basic table definitions, CRUD operations, primary and unique key constraints, simple indexing,
and inner joins using a SQL-like interface. The system includes an interactive REPL and is demonstrated
through a small web application that performs CRUD operations against the database.

---

## Design Goals

The goal of this project is to demonstrate an understanding of how relational databases work internally,
rather than to fully reimplement SQL or a production-grade database system.

Key goals:
- Simplicity and clarity over completeness
- Correct handling of relational concepts (tables, keys, indexes)
- Clear separation of parsing, execution, and storage layers
- Easy-to-read and well-documented code

---

## System Architecture

The system is organized into four main layers:

1. **REPL** – An interactive command-line interface for entering SQL-like commands  
2. **Parser** – Converts SQL strings into structured command objects  
3. **Execution Engine** – Validates and executes commands  
4. **Database Layer** – Stores tables, rows, and indexes  

This layered architecture mirrors real-world database systems while remaining intentionally simple.

---

## SQL Grammar and Parsing Approach

This project uses a constrained, SQL-like grammar designed specifically for this implementation.
Rather than using a full SQL parser or third-party libraries, the system employs a hand-written parser
based on tokenization and pattern matching.

Only a minimal subset of SQL is supported, chosen to cover core relational operations while keeping
the implementation understandable and deterministic.

### Supported Statements

- `CREATE TABLE`
- `INSERT INTO`
- `SELECT`
- `UPDATE`
- `DELETE`
- `INNER JOIN` (equality-based)

### Grammar Overview (Simplified)

- `CREATE TABLE table_name (column type [PRIMARY KEY] [UNIQUE], ...)`
- `INSERT INTO table_name VALUES (value, ...)`
- `SELECT columns FROM table_name [WHERE column = value]`
- `SELECT ... FROM table1 JOIN table2 ON column = column`
- `UPDATE table_name SET column = value WHERE column = value`
- `DELETE FROM table_name WHERE column = value`

This approach allows precise control over supported features and simplifies error handling,
while still providing a familiar SQL-like interface.

---

## Data Model

- **Database**: A container for multiple tables  
- **Table**: Stores schema, rows, and indexes  
- **Row**: Represented as key-value mappings  
- **Index**: Hash-based indexes for primary and unique keys  

Primary keys and unique constraints are enforced using in-memory indexes to ensure fast lookups
and data integrity.

---

## Indexing and Constraints

- Primary keys uniquely identify rows
- Unique constraints prevent duplicate values
- Hash-based indexes allow constant-time equality lookups

---

## Join Strategy

The system supports basic inner joins using a nested loop join strategy.
For each row in the left table, matching rows in the right table are found
based on an equality condition.

This approach prioritizes correctness and clarity over performance.

---

## Interactive REPL

The project includes an interactive REPL that allows users to execute SQL-like
commands directly against the database and view results in real time.

---

## Web Application

A simple web application is included to demonstrate real-world usage of the database.
The application performs CRUD operations against the custom RDBMS, proving that the
database can support application-level workflows.

---

## Limitations

- Data is stored in memory only
- Only `INT` and `TEXT` data types are supported
- No transactions or concurrency control
- Limited SQL grammar by design

