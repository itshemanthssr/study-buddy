---
title: "SQL Fundamentals, Data Types, Constraints & Querying"
source_file: "SQLPart1FundamentalsandQueries.pdf"
total_pages: 11
---

# SQL Fundamentals, Data Types, Constraints & Querying

## 1. Data, Database, DBMS vs. RDBMS & ACID Properties

### Core Definitions

**Data:** A raw fact that helps describe the properties (attributes) of an object/entity. Example

entity *Sai* has attributes: Name ( `'Sai'` ), Age ( `22` ), Gender ( `Male` ), Location ( `DCL` ), Phone
( `987654321` ), Email ( `saip@gmail.com` ), Blood Group ( `A+` ), Qualification ( `B.Tech` ).

**Database:** A place or medium where data is stored in a systematic, organized manner. Inside a

database, we perform **CRUD** operations: **C**reate / Insert, **R**ead / Retrieve, **U**pdate / Modify, **D**elete
/ Drop.

**DBMS (Database Management System):** Software that helps maintain and manage a

database. Main features are **Security** and **Authorization**. Data is stored in the form of **files**,
and we communicate using any form of query language. Types of DBMS include RDBMS, NoSQL,
OODBMS, Hierarchical DBMS, and Network DBMS.

**RDBMS (Relational Database Management System):** A type of DBMS software that stores

data in **tables** (rows and columns) and also provides security and authorization. We
communicate with an RDBMS using **Structured Query Language (SQL)**.

### Comparison: DBMS vs. RDBMS

| Feature | DBMS | RDBMS |
| --- | --- | --- |
| Definition | Software used to store and manage data. | Type of DBMS storing data in related tables. |
| Data Storage | Files or other structured formats. | Rows and columns (tables). |
| Query | Uses general query language. | Uses Structured Query Language |
| Language |  | (SQL). |
| Relationships | Does not necessarily support relationships; data integration not directly enforced. | Supports relationships & integration using primary keys and foreign keys. |
| Normalization | Limited or no normalization performed. | Supports normalization to reduce data redundancy. |
| Data | Compatible with small amounts of | Compatible with large amounts of |
| Handling | simple data. | complex data. |
| ACID Support | Not strictly followed. | Strictly follows ACID properties. |
| Multi-User | Limited multi-user support. | Strong concurrent multi-user support. |
| Examples | File system, flat datasets. | MySQL, Oracle Database, Microsoft SQL Server, PostgreSQL. |

### ACID Properties (Transaction Example: Transfer ₹100 from A to B)

Initial state: Account A = ₹500, Account B = ₹300. Transaction steps: (1) Subtract ₹100 from A; (2) Add ₹100 to B.

**Atomicity:** All-or-nothing. If the transaction fails after step 1 but before step 2, the system rolls

back so A stays ₹500 and B stays ₹300. Either both steps succeed or neither does.

**Consistency:** Ensures database rules and totals remain valid before and after the transaction

(total balance remains ₹800).

**Isolation:** If another transaction simultaneously transfers ₹50 from B to C, isolation ensures

concurrent transactions do not interfere with each other and no intermediate states are visible.

**Durability:** Once the ₹100 transfer is committed, it remains permanently stored even if the

system crashes immediately after. On recovery, A reflects ₹400 and B reflects ₹400.

## 2. Relational Model & E. F. Codd’s Rules

The **Relational Model** is a theory proposed by data scientist **Edgar Frank Codd (E. F.**

**Codd)**. It suggests that data must be stored in the form of **tables**. Any DBMS software that

follows the relational model becomes an **RDBMS**.

**Horizontal → Rows / Records / Tuples**

**Col 1** **Col 2** **Col 3**

**Vertical ↓**

1 Cell =

**CELL**

Columns / Attributes
Single Value
or Fields
val val val
Figure 1.1: Relational table terminology — rows (tuples), columns (attributes), and single-valued cells.

### Four Core Rules Covered in Class

**Rule 1 (Single Value):** Data entered into a cell must be a **single (atomic) value**.

**Rule 2 (Connecting Tables):** Data cannot be dumped redundantly across unrelated tables;

when needed, establish connections between tables using **key attributes** (primary key &
foreign key).

**Rule 3 (Metadata):** In RDBMS, all data is stored in the form of tables, including **metadata**.

Metadata is “data about data” (auto-generated details stored inside meta/system tables).

**Rule 4 (Data Validation):** Data can be validated in two ways:

1. By assigning **data types** (*mandatory*).
2. By assigning **constraints** (*optional*).

## 3. SQL Data Types

A **data type** determines what kind of data can be stored in a particular column/memory
location. The `size` specifies the maximum number of characters allowed for one single value
inside that column.

| Data Type | Syntax | Max Size / Range | Behavior & Key Rules |
| --- | --- | --- | --- |
| CHAR | CHAR(size) | Max: 2000 bytes/chars | Accepts alphabets ( a–z ), digits ( 0–9 ), alphanumeric & special chars. Must be in single quotes ( '...' ). Fixed-length memory allocation: for CHAR(5) storing 'DCL' , 2 unused slots remain wasted. Size is mandatory. |
| VARCHAR | VARCHAR(size) | Max: 2000 | Accepts same character set in single quotes. Variable-length memory allocation: for VARCHAR(5) storing 'DCL' , 2 unused slots are returned to data memory. |
| VARCHAR2 | VARCHAR2(size ) | Max: 4000 | Updated Oracle version of VARCHAR . Variable-length; Oracle automatically converts VARCHAR to VARCHAR2 . |
| NUMBER | NUMBER NUMBER(p) NUMBER(p, s) | Precision p : 1–38 Scale s : −84 to 127 (default 0 ) | Stores only numeric values. Precision (p) is the total number of digits (integer part when s=0 ). Scale (s) is the number of decimal digits. |
| DATE | DATE | Oracle format | Stores calendar dates. Oracle formats: 'DD- MON-YYYY' (e.g., '09-JUN-2026' ) or 'DD- MON-YY' ( '09-JUN-26' ). |
| CLOB | CLOB | Up to 4 GB | Character Large Object — stores huge amounts of character-based text data. |
| BLOB | BLOB | Up to 4 GB | Binary Large Object — stores binary data such as photos, audio flies, documents, and videos. |

## 4. Constraints & Key Integrity Rules

**Constraints** are rules assigned to columns to enforce extra data validations. The six main constraint types are: `UNIQUE` , `NOT NULL` , `CHECK` , `PRIMARY KEY` , `FOREIGN KEY` , and `DEFAULT` .

**1. UNIQUE:** Prevents duplicate/repeated values in a column.

**2. NOT NULL:** Prevents `NULL` values. **NULL** means empty/nothing (unknown). Performing any

arithmetic operation with `NULL` returns `NULL` .

**3. CHECK:** Applies an extra validation condition to a column (e.g., `CHECK (LENGTH(phone_no)`

`= 10)` ). If satisfied, data is accepted; otherwise rejected.

**4. DEFAULT:** Supplies a fallback value when no value is explicitly provided on insert.

**5. PRIMARY KEY (PK):** Uniquely identifies every record in a table.

Cannot accept duplicate values or `NULL` values (must be a combination of **UNIQUE + NOT**

**NULL**).

A table can have **only one** primary key (composite PK allowed across columns). Not
mandatory, but highly recommended for effective retrieval.

**6. FOREIGN KEY (FK) / Referential Integrity Constraint:** Establishes a connection between

multiple tables.
Accepts both **duplicate** and **NULL** values (cannot be the PK combination of UNIQUE + NOT
NULL by default).
A table can have **multiple** foreign key columns.
The referenced column in the parent table must have a `PRIMARY KEY` or `UNIQUE` constraint.
Always resides in the **child table**, but belongs logically to the **parent table**.
You may rename the FK column in the child table, but its **data type must match** the parent
column.
Only values present in the parent’s referenced column (or `NULL` ) may be inserted into the FK
column.

| Table (Role) | Columns & Constraints | Sample Relationship |  |  |
| --- | --- | --- | --- | --- |
| DEPT (Parent) | deptno NUMBER(2) PK , dname VARCHAR(20) UN , loc VARCHAR(20) | 10 (HR) , 20 (Development) | (Testing) , | 30 |
| CUSTOMER | cid VARCHAR(3) PK , cname | C01 (Muni) , | C02 (Sai) |  |
| (Parent) | VARCHAR(20) |  |  |  |
| EMPLOYEE | emp_id CHAR(5) PK , emp_name | DCL01 (Sai) | → dept 10, | cus |
| (Child) | VARCHAR(25) UN , salary NUMBER(6) , deptno NUMBER(2) FK , cus_id VARCHAR(4) FK | C01 DCL03 (Vinay) → dept 10, cus NULL |  |  |

## 5. Overview of SQL Languages

SQL is divided into five sub-languages based on whether commands modify structure, data,
transactions, permissions, or queries:

| Acronym | Full Form | Purpose | Statements |  | Auto- Commit? |
| --- | --- | --- | --- | --- | --- |
| DDL | Data Defni ition Language | Works on table structure | CREATE , RENAME , ALTER , TRUNCATE , | DROP | Yes (auto- saved) |
| DML | Data Manipulation Language | Works on table data (rows) | INSERT , UPDATE , DELETE |  | No (needs COMMIT) |
| TCL | Transaction Control Language | Controls DML transactions | COMMIT , ROLLBACK , SAVEPOINT |  | — |
| DCL | Data Control Language | Controls data fol w / access between users | GRANT , REVOKE |  | Yes |
| DQL | Data Query Language | Retrieves / fetches data | SELECT |  | Read-only |

## 6. DQL Basics: SELECT, Projection, DISTINCT,

## Expressions & Aliases

### Core DQL Retrieval Concepts

**SELECT:** Retrieves data from tables and displays it as a result set.

**Projection:** Retrieving data from a table by selecting **only specific columns**.

**Selection:** Retrieving data by selecting both **rows and columns** (using `WHERE` ).

**Join:** Retrieving data from **multiple tables simultaneously**.

```sql
SELECT * | [DISTINCT] col_name / expression [alias]
FROM   [schema.]table_name;
```

**Execution Order:** `FROM` always executes **first** (locates the schema/database and table),

followed by `SELECT` . The asterisk ( `*` ) selects all columns; the semicolon ( `;` ) terminates the
query. Columns may be qualified as `table_name.col_name` .

### DISTINCT Clause

Removes duplicate/repeated rows from the result table. It must be written as the **first**

**argument** inside `SELECT` . When multiple columns follow `DISTINCT` , duplicates are removed based on the **combination** of all listed columns.

```sql
-- Unique branches only
SELECT DISTINCT branch FROM student;
```

```sql
-- Unique (branch, percentage) combinations
SELECT DISTINCT branch, per FROM student;
```

### Expressions & Using Table Prefix with *

An **expression** is any statement combining operators and operands that executes to produce
a value (e.g., `1 + 2 = 3` , `sal * 12` ).

```sql
-- Annual salary of employees
SELECT ename, sal * 12 FROM emp;
```

```sql
-- ERROR: Cannot combine bare * with another expression in Oracle
-- SELECT *, sal * 6 FROM emp;  -- ORA-00923: FROM keyword not found where
expected
```

```sql
-- CORRECT: Prefix * with table name or alias
SELECT emp.*, sal * 6 FROM emp;
```

```sql
-- Quarter-term salary (sal*12/4 = sal*3)
SELECT emp.*, sal * 3 FROM emp;
```

```sql
-- Salary after 13% hike vs. 4% deduction
SELECT sal + sal * 13/100 FROM emp;   -- or: sal + sal * 0.13
SELECT sal - sal * 4/100  FROM emp;   -- or: sal - sal * 0.04
```

### Aliases

An **alias** is an alternative temporary name given to a column or table inside the result set. It
can be assigned with or without the `AS` keyword. To preserve **case sensitivity** or include

**spaces**, enclose the alias in **double quotes** ( `"..."` ).

```sql
SELECT ename AS emp_name, sal salary, sal * 12 "Annual Sal"
```

```sql
FROM   emp;
```

```sql
-- Table alias example
```

```sql
SELECT e.* FROM emp e;
```

## 7. Selection & Filtering with the WHERE Clause

Used to **filter records (rows)** based on a condition.
Executes **row-by-row** and evaluates to a boolean result ( `TRUE` / `FALSE` ).

**Cannot accept multi-row (aggregate) functions** (e.g., `SUM` , `MAX` ).

**Execution Order:** `FROM` (1) → `WHERE` (2) → `SELECT` (3). Because `WHERE` executes *before*

`SELECT` , column aliases created in `SELECT` **cannot** be used in `WHERE` (raises `Invalid`

```sql
identifier ).
```

```sql
SELECT * | [DISTINCT] col_name / exp [alias]
FROM   table_name
```

```sql
WHERE  <filter_condition>;
```

**Worked Examples (Source pp. 33–36)**

```sql
-- 1. Employees working in deptno 10
SELECT ename FROM emp WHERE deptno = 10;
```

```sql
-- 2. Name & salary of employees earning more than 2500
SELECT ename, sal FROM emp WHERE sal > 2500;
```

```sql
-- 3. Case sensitivity of string literals ('analyst' returns no rows selected)
```

```sql
SELECT * FROM emp WHERE job = 'ANALYST';
```

```sql
-- 4. Details of employee named KING
```

```sql
SELECT * FROM emp WHERE ename = 'KING';
```

```sql
-- 5. Hired on 03-DEC-1981 (must supply full date in Oracle)
```

```sql
SELECT ename, hiredate FROM emp WHERE hiredate = '03-DEC-1981';
```

```sql
-- 6. Hired after 1982 / before 1981
```

```sql
SELECT * FROM emp WHERE hiredate > '31-DEC-1982';
SELECT * FROM emp WHERE hiredate < '01-JAN-1981';
```

```sql
-- 7. Details + annual salary where annual salary < 20000 (repeat expression,
NOT alias!)
SELECT emp.*, sal * 12 AS annual_sal
FROM   emp
```

```sql
WHERE  sal * 12 < 20000;
```

## 8. Operators in SQL

SQL supports eight categories of operators:
1. **Arithmetic:** `+` , `-` , `*` , `/`
2. **Concatenation:** `||` (pipe symbol in Oracle; merges strings)
3. **Comparison:** `=` , `!=` or `<>` (not equal)
4. **Relational:** `<` , `>` , `<=` , `>=`
5. **Logical:** `AND` , `OR` , `NOT`
6. **Special:** `IN` , `NOT IN` , `BETWEEN` , `NOT BETWEEN` , `IS` , `IS NOT` , `LIKE` , `NOT LIKE`
7. **Subquery:** `ALL` , `ANY` , `EXISTS` , `NOT EXISTS` *(covered in Parts 2 & 4)*
8. **Set:** `UNION` , `UNION ALL` , `INTERSECT` , `MINUS` *(covered in Part 4)*

### Concatenation ( || ) & Comparison ( != / <> )

```sql
-- Merge strings with a space
```

```sql
SELECT first_name || ' ' || last_name AS full_name FROM emp WHERE deptno = 60;
SELECT 'MR. ' || ename AS emp_name FROM emp;
```

```sql
-- Not equal to 30
SELECT * FROM emp WHERE deptno <> 30;   -- same as: WHERE deptno != 30;
```

### Logical Operators: AND, OR, NOT

**AND:** Returns `TRUE` only if **all** conditions are satisfied.

**OR:** Returns `TRUE` if **at least one** condition is satisfied. Always repeat the column name ( `job =`

```sql
'MANAGER' OR job = 'CLERK' , not job = 'MANAGER' OR 'CLERK' ).
```

**NOT:** Unary operator returning `TRUE` when the given condition is `FALSE` . Use parentheses `()`

to control precedence when mixing `AND` and `OR` .

```sql
-- Managers in dept 20
SELECT * FROM emp WHERE job = 'MANAGER' AND deptno = 20;
```

```sql
-- Salary > 1000 and < 3000
SELECT ename, sal FROM emp WHERE sal > 1000 AND sal < 3000;
```

```sql
-- Hired in 1987
SELECT * FROM emp WHERE hiredate >= '01-JAN-1987' AND hiredate <= '31-DEC-1987';
```

```sql
-- Manager or Clerk working in dept 20 (parentheses required!)
SELECT * FROM emp WHERE (job = 'MANAGER' OR job = 'CLERK') AND deptno = 20;
```

```sql
-- NOT earning < 2000 in dept 30
SELECT * FROM emp WHERE NOT (sal < 2000 AND deptno = 30);
```

### Special Operators: IN, NOT IN, BETWEEN, NOT BETWEEN

| Operator | Syntax | Behavior & Example |
| --- | --- | --- |
| IN | col IN (v1, v2, v3, ...) | Multi-value equality check (1 LHS vs. many RHS). WHERE job IN ('MANAGER', 'CLERK') |
| NOT IN | col NOT IN (v1, v2, ...) | Rejects rows matching any listed value. WHERE job NOT IN ('MANAGER', 'CLERK') |
| BETWEEN | col BETWEEN low AND high | Inclusive range check ( >= low AND <= high ). WHERE sal BETWEEN 1000 AND 3000 |

|  | Operator NOT BETWEEN | Syntax col NOT BETWEEN low AND high | Behavior & Example Rejects rows inside the given inclusive range. WHERE sal NOT BETWEEN 1000 AND 3000 Re |
| --- | --- | --- | --- |

### Special Operators: IS NULL & IS NOT NULL

`NULL` cannot be compared using `=` or `!=` . Always use `IS NULL` to match empty values and
`IS NOT NULL` to match non-empty values.

```sql
-- Employees not receiving commission
SELECT * FROM emp WHERE comm IS NULL;
```

```sql
-- Employees with no reporting manager
SELECT * FROM emp WHERE mgr IS NULL;
```

```sql
-- Employees receiving commission
SELECT * FROM emp WHERE comm IS NOT NULL;
```

### Special Operators: LIKE & NOT LIKE (Pattern Matching)

Uses two wildcard characters: `%` **(percent)** matches 0 to many characters; `_` **(underscore)**
matches exactly **1 character**. `NOT LIKE` rejects rows matching the pattern.

| Condition Description | Pattern | Example Matches / Notes |
| --- | --- | --- |
| Starts with 'A' | 'A%' | ALLEN, ADAMS |
| Ends with 'R' / ends with 'ES' | '%R' / '%ES' | MILLER, TURNER / JAMES |
| Starts with 'A' and ends with | 'A%S' | ADAMS |
| 'S' |  |  |
| Contains character 'T' | '%T%' | TURNER, SCOTT, MARTIN |
| At least two 'S' characters | '%S%S%' | Matches any row with 2+ 'S' |
| Consecutive 'LL' | '%LL%' | ALLEN, MILLER |
| Exactly 4 characters | '____' | 4 underscores (e.g., KING, FORD) |
| 2nd character is 'A' | '_A%' | WARD, MARTIN, JAMES |
| Starts with 'J' , ends with 'S' , 5 | 'J___S' | JAMES |
| chars |  |  |
| Hired in September / 3-digit salary | '%SEP%' / '___' | hiredate LIKE '%SEP%' / sal LIKE '___' |
| Does NOT contain 'A' | NOT LIKE '%A%' | Rejects any name with 'A' |

**Comprehensive Multi-Condition Query (Source pp. 55–56)**

```sql
-- Note: Fixed grouping parentheses around OR conditions compared to raw
handwritten draft
SELECT ename, sal, hiredate, job, deptno, sal * 12 AS annual_sal
```

```sql
FROM   emp
WHERE  (ename LIKE '%A%' OR ename LIKE '%S%')
  AND  ename NOT LIKE 'A%'
```

```sql
  AND  ename NOT LIKE 'S%'
  AND  (hiredate BETWEEN '01-DEC-1981' AND '31-DEC-1981'
        OR hiredate BETWEEN '01-JUN-1981' AND '30-JUN-1981')
  AND  sal * 12 BETWEEN 13000 AND 50000
```

```sql
  AND  comm IS NOT NULL
  AND  mgr IS NOT NULL
  AND  job IN ('ANALYST', 'PRESIDENT', 'CLERK')
```

```sql
  AND  sal LIKE '____'
  AND  sal NOT LIKE '4___'
  AND  deptno IN (40, 60);
```
