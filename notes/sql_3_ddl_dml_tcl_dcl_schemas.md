---
title: "DDL, DML, TCL, DCL & Reference Schemas"
source_file: "SQLPart3DDLDMLTCLDCLandReferenceSchemas.pdf"
total_pages: 8
---

# DDL, DML, TCL, DCL & Reference Schemas

## 1. DDL — Data Definition Language

DDL creates or modifies the **structure of database objects** (Tables, Views, Indexes, Triggers,
Sequences). All DDL commands are **auto-committed** (permanently saved immediately). Statements: `CREATE` , `RENAME` , `ALTER` , `TRUNCATE` , `DROP` (plus Oracle’s `FLASHBACK` & `PURGE` ).

### 1.1 CREATE TABLE (Three Constraint Styles)

```sql
-- Style 1: Column-level constraints
CREATE TABLE products (
    prd_id    NUMBER(7)    PRIMARY KEY,
```

```sql
    prd_name  VARCHAR2(15) UNIQUE NOT NULL,
    prd_type  VARCHAR2(15) NOT NULL,
    prd_price NUMBER(4)    NOT NULL CHECK (prd_price > 800)
```

```sql
);
```

```sql
-- Style 2: Table-level constraints (with Foreign Keys)
```

```sql
CREATE TABLE orders (
    ord_id    NUMBER,
    ord_date  DATE NOT NULL,
    ord_value NUMBER(4),
```

```sql
    pid       NUMBER(7),
    cid       NUMBER(4),
    PRIMARY KEY (ord_id),
```

```sql
    CHECK (ord_value > 0),
    FOREIGN KEY (pid) REFERENCES products(prd_id),
    FOREIGN KEY (cid) REFERENCES customers(cid)
```

```sql
);
```

```sql
-- Style 3: Named constraints (recommended for easy DROP CONSTRAINT later)
```

```sql
CREATE TABLE persons (
    person_id   NUMBER,
    person_name VARCHAR2(20),
```

```sql
    pho_no      NUMBER(10),
    location    VARCHAR2(20),
    dno         NUMBER,
    CONSTRAINT persons_id_pk   PRIMARY KEY (person_id),
```

```sql
    CONSTRAINT check_phno      CHECK (LENGTH(pho_no) = 10),
    CONSTRAINT persons_dept_fk FOREIGN KEY (dno) REFERENCES dept(deptno)
);
```

```sql
-- Inspect constraints on a table (table name MUST be UPPERCASE in Oracle
metadata)
```

```sql
SELECT * FROM user_constraints WHERE table_name = 'EMP';
```

### 1.2 Copying a Table (CTAS)

Copies only column names, data types, and optionally rows — **constraints are not copied**.

```sql
-- Copy structure WITH all records
```

```sql
CREATE TABLE emp_copy  AS SELECT * FROM emp;
```

```sql
-- Copy structure ONLY (without records)
```

```sql
CREATE TABLE emp_copy1 AS SELECT * FROM emp WHERE 1 = 2;
```

### 1.3 RENAME & ALTER TABLE Operations

```sql
-- Rename an existing table
RENAME persons TO zombies;
```

```sql
-- 1. Add a column
ALTER TABLE zombies ADD zombie_age NUMBER(3);
```

```sql
-- 2. Drop a column (COLUMN keyword is mandatory)
```

```sql
ALTER TABLE zombies DROP COLUMN zombie_age;
```

```sql
-- 3. Rename a column
```

```sql
ALTER TABLE zombies RENAME COLUMN person_name TO zombie_name;
```

```sql
-- 4. Modify data type / size
```

```sql
ALTER TABLE zombies MODIFY zombie_name VARCHAR2(25);
```

```sql
-- 5. Modify NULL / NOT NULL
```

```sql
ALTER TABLE zombies MODIFY zombie_name VARCHAR2(25) NOT NULL;
ALTER TABLE zombies MODIFY zombie_age  NUMBER(3) NULL;
```

```sql
-- 6. Add / Drop a named constraint
ALTER TABLE zombies ADD  CONSTRAINT phno_un UNIQUE (phone_no);
ALTER TABLE zombies DROP CONSTRAINT phno_un;
```

```sql
-- 7. Add a Foreign Key (2 steps)
ALTER TABLE zombies ADD dno NUMBER;
ALTER TABLE zombies ADD CONSTRAINT dno_fk FOREIGN KEY (dno) REFERENCES
```

```sql
dept(deptno);
```

### 1.4 TRUNCATE, DROP, FLASHBACK & PURGE (Oracle)

`TRUNCATE TABLE table_name;` — Deletes **all rows** permanently while keeping table structure.
`DROP TABLE table_name;` — Removes the table object. In Oracle, it moves into the **recycle**

```sql
bin ( SELECT * FROM recyclebin; ).
```

`FLASHBACK TABLE table_name TO BEFORE DROP;` — Oracle-only command to restore a
dropped table from the recycle bin.
`PURGE TABLE table_name;` — Permanently deletes a table from the recycle bin. To bypass the
recycle bin directly: `DROP TABLE table_name PURGE;` (or with FKs: `DROP TABLE table_name`

```sql
CASCADE CONSTRAINTS PURGE; ).
```

## 2. DML — Data Manipulation Language

DML modifies the **data (rows)** inside a table using `INSERT` , `UPDATE` , and `DELETE` . DML commands are **not auto-committed** — run `COMMIT;` to save permanently.

### 2.1 INSERT (Oracle & MySQL Syntaxes)

```sql
-- Syntax 1: All columns in order
INSERT INTO zombies VALUES (1001, 'Jyothi', 987865321, 'Haveri', 22);
```

```sql
-- Syntax 2: Specific columns
INSERT INTO zombies (zombie_id, zombie_name, zombie_age) VALUES (1003, 'Madhu',
22);
```

```sql
-- Syntax 3 (Oracle): Multi-row INSERT ALL
INSERT ALL
  INTO zombies (zombie_id, zombie_name, zombie_age) VALUES (1004, 'Tejashwini',
```

```sql
22)
  INTO zombies (zombie_id, zombie_name, zombie_age) VALUES (1005, 'Sai', 22)
  INTO zombies (zombie_id, zombie_name, zombie_age) VALUES (1006, 'Nandita', 20)
```

```sql
SELECT * FROM dual;
```

```sql
-- Syntax 3b (MySQL): Multi-row INSERT
```

```sql
INSERT INTO zombies (zombie_id, zombie_name)
VALUES (1001, 'Tom'), (1002, 'Muni'), (1003, 'Sai');
```

```sql
-- Syntax 4 (Common to Oracle & MySQL): Insert from SELECT
INSERT INTO zombies (zombie_id, zombie_name)
SELECT empno, ename FROM emp WHERE deptno = 20;
```

### 2.2 UPDATE & DELETE

```sql
-- Update ALL rows (no WHERE clause)
```

```sql
UPDATE zombies SET zombie_loc = 'Mysore';
```

```sql
-- Update SPECIFIC rows
UPDATE zombies SET zombie_age = 20 WHERE zombie_id LIKE '7%';
```

```sql
-- "Delete" a single cell's value (use UPDATE to set NULL)
UPDATE zombies SET zombie_loc = NULL WHERE zombie_name = 'Sai';
```

```sql
-- Delete ALL rows vs. SPECIFIC rows
DELETE FROM zombies;
```

```sql
DELETE FROM zombies WHERE zombie_id LIKE '7%';
```

## 3. TCL — Transaction Control Language

TCL controls transactions performed by DML commands:
`COMMIT;` — Saves all pending DML changes permanently inside the database.
`ROLLBACK;` — Undoes all uncommitted changes back to the last `COMMIT` .
`SAVEPOINT name;` — Creates a temporary checkpoint inside a transaction so you can roll back
*part* of the transaction ( `ROLLBACK TO name;` ) instead of everything.

```sql
-- Initial committed STUDENT rows: (S01,'A',21), (S02,'B',22), (S03,'C',21)
```

```sql
COMMIT;
INSERT INTO student VALUES ('S04', 'D', 21);
UPDATE student SET sage = 23 WHERE sname = 'B';
```

```sql
ROLLBACK;  -- Reverts back to 3 original rows
```

```sql
INSERT INTO student VALUES ('S04', 'D', 21);
SAVEPOINT s1_insert;
```

```sql
UPDATE student SET sage = 16;
SAVEPOINT s2_update;
```

```sql
DELETE FROM student WHERE sid IN ('S01', 'S04');
SAVEPOINT s3_delete;
```

```sql
ROLLBACK TO s2_update;  -- Restores all 4 rows with age 16
ROLLBACK TO s1_insert;  -- Restores all 4 rows with original ages
```

## 4. DCL — Data Control Language

DCL controls data access and permissions between database users using `GRANT` and `REVOKE` .

```sql
-- Grant SELECT permission on HR.JOBS to user SCOTT
```

```sql
GRANT SELECT ON jobs TO scott;
-- SCOTT queries the granted table as:
SELECT * FROM hr.jobs;
```

```sql
-- Take back permission from SCOTT
REVOKE SELECT ON jobs FROM scott;
```

## 5. Interview Comparison: DELETE vs. DROP vs.

## TRUNCATE

| Aspect | DELETE | TRUNCATE | DROP |
| --- | --- | --- | --- |
| Command | DML | DDL | DDL |
| Type |  |  |  |
| What It | Specifci or all rows | All rows at once | Entire table & |
| Removes |  |  | structure |
| Table | Remains usable | Remains usable | Removed (table ceases |
| Structure |  |  | to exist) |
| WHERE | Yes | No | No |
| Clause? |  |  |  |
| Execution | Slower (row-by-row) | Faster (all at once) | Fastest |
| Speed |  |  |  |
| Rollback / | Yes, via ROLLBACK | No (auto-committed) | Only via Oracle |
| Recovery | before COMMIT |  | FLASHBACK (not after PURGE ) |

## 6. Reference Schemas: HR Tables, SCOTT.EMP &

## Practice DDL

### 6.1 Oracle HR Schema Tables (Source p. 137)

```sql
REGIONS : region_id , region_name
```

```sql
COUNTRIES : country_id , country_name , region_id
```

```sql
LOCATIONS : location_id , street_address , postal_code , city , state_province ,
```

```sql
country_id
```

```sql
DEPARTMENTS : department_id , department_name , manager_id , location_id
```

```sql
JOBS : job_id , job_title , min_salary , max_salary
```

```sql
EMPLOYEES : employee_id , first_name , last_name , email , phone_number , hire_date ,
```

```sql
job_id , commission_pct , manager_id , department_id
```

```sql
JOB_HISTORY : employee_id , start_date , end_date , job_id , department_id
```

### 6.2 SCOTT.EMP Reference Dataset (14 Rows, Source p. 138)

| EMPNO | ENAME | JOB | MGR | HIREDAT E | SAL | COMM | DEPTNO |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7369 | SMITH | CLERK | 7902 | 17-DEC- 80 | 800 | — | 20 |
| 7499 | ALLEN | SALESMA N | 7698 | 20-FEB- 81 | 1600 | 300 | 30 |
| 7521 | WARD | SALESMA N | 7698 | 22-FEB- 81 | 1250 | 500 | 30 |
| 7566 | JONES | MANAGER | 7839 | 02-APR- 81 | 2975 | — | 20 |
| 7654 | MARTIN | SALESMA N | 7698 | 28-SEP- 81 | 1250 | 1400 | 30 |
| 7698 | BLAKE | MANAGER | 7839 | 01-MAY- 81 | 2850 | — | 30 |
| 7782 | CLARK* | MANAGER | 7839 | 09-JUN-81 | 2450 | — | 10 |
| 7788 | SCOTT | ANALYST | 7566 | 19-APR- 87 | 3000 | — | 20 |
| 7839 | KING | PRESIDEN T | — | 17-NOV- 81 | 5000 | — | 10 |
| 7844 | TURNER | SALESMA N | 7698 | 08-SEP- 81 | 1500 | 0 | 30 |
| 7876 | ADAMS | CLERK | 7788 | 23-MAY- 87 | 1100 | — | 20 |
| 7900 | JAMES | CLERK | 7698 | 03-DEC- 81 | 950 | — | 30 |
| 7902 | FORD | ANALYST | 7566 | 03-DEC- 81 | 3000 | — | 20 |
| 7934 | MILLER | CLERK | 7782 | 23-JAN-82 | 1300 | — | 10 |

**Written “CLERK” in the handwritten sheet for EMPNO 7782; standard Oracle SCOTT.EMP name is*

*CLARK.*

### 6.3 SQL*Plus Utility Commands & E-Commerce DDL Practice (Source

### pp. 139–141)

```sql
-- SQL*Plus formatting & connection helpers
```

```sql
SET PAGES 100 LINES 100;
CLR SCR;       -- Clear screen (also: CLEAR SCREEN;)
CONN;          -- Connect to a user session (also: CONNECT;)
```

```sql
-- 6-Table E-Commerce Schema Relationships (p. 141)
-- 1. CUSTOMERS (customer_id PK, customer_name, email UN NN, phone_number UN NN
```

```sql
CHECK=10, city, reg_date)
-- 2. CATEGORIES (category_id PK, category_name, description, created_date,
status DEFAULT 'Active' CHECK IN ('Active','Inactive'))
-- 3. PRODUCTS (product_id PK, product_name, price, stock_qty, category_id FK ->
```

```sql
categories, brand, added_date)
-- 4. ORDERS (order_id PK, order_date, customer_id FK -> customers,
total_amount, order_status, shipping_address)
```

```sql
-- 5. ORDER_ITEMS (order_item_id PK, order_id FK -> orders, product_id FK ->
products, quantity, unit_price, subtotal)
-- 6. PAYMENTS (payment_id PK, order_id FK -> orders, payment_date,
```

```sql
payment_method, payment_amount, payment_status CHECK)
```
