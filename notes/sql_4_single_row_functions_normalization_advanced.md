---
title: "Single-Row Functions, Normalization & Correlated Subqueries"
source_file: "SQLPart4SingleRowFunctionsNormalizationandAdvanced.pdf"
total_pages: 8
---

# Single-Row Functions, Normalization & Correlated Subqueries

## 1. Single-Row String Functions & DUAL Table

**DUAL** is Oracle’s dummy table containing 1 row and 1 column, used to evaluate expressions

and functions directly (e.g., `SELECT LENGTH('Munisai') FROM dual;` → `7` ).

| Function | Syntax | Example & Output |
| --- | --- | --- |
| LENGTH | LENGTH(str) | LENGTH('dhee coding lab') → 15 (counts spaces too) |
| CONCAT | CONCAT(str1, str2) | CONCAT('Roshni', 'Gomes') → 'RoshniGomes' |
| UPPER / LOWER | UPPER(str) / LOWER(str) | UPPER('muni sai') → 'MUNI SAI' |
| INITCAP | INITCAP(str) | INITCAP('dhee CODING lAB') → 'Dhee Coding Lab' |
| SUBSTR | SUBSTR(str, start [, len]) | SUBSTR('BANGALORE', 1, 4) → 'BANG' SUBSTR('BANGALORE', -3, 2) → 'OR' SUBSTR('BANGALORE', 4) → 'GALORE' |
| REVERSE | REVERSE(str) | REVERSE('ANUSHA') → 'AHSUNA' |
| REPLACE | REPLACE(str, search [, new]) | REPLACE('MALAYALAM', 'Y', 'Z') → 'MALAZALAM' REPLACE('MALAYALAM', 'L') → 'MAAYAAM' (removes 'L' ) |
| INSTR | INSTR(str, sub [, pos [, occ]]) | Returns 1-based index ( 0 if absent). INSTR('MALAYALAM', 'A', 1, 2) → 4 INSTR('MALAYALAM', 'A', -1, 2) → 6 |
| TRIM | TRIM([ch FROM] str) | TRIM('A' FROM 'AKANSA') → 'KANS' ; default removes spaces |
| LTRIM / RTRIM | LTRIM(str [, ch]) RTRIM(str [, ch]) | LTRIM('Ananya', 'A') → 'nanya' RTRIM('Ananya', 'a') → 'Anany' |
| LPAD / RPAD | LPAD(str, len, pad) RPAD(str, len, pad) | LPAD('8181', 10, '*') → '******8181' RPAD('9347', 10, '@') → '9347@@@@@@' |

```sql
-- Count occurrences of 'A' in 'MALAYALAM'
SELECT LENGTH('MALAYALAM') - LENGTH(REPLACE('MALAYALAM', 'A')) FROM dual;  -- 4
```

```sql
-- First half uppercase, second half lowercase
SELECT UPPER(SUBSTR(ename, 1, LENGTH(ename)/2)) ||
```

```sql
       LOWER(SUBSTR(ename, LENGTH(ename)/2 + 1)) FROM emp;
```

```sql
-- Employees whose name has EXACTLY 2 'A' characters (using INSTR)
```

```sql
SELECT * FROM emp
WHERE INSTR(ename, 'A', 1, 2) != 0 AND INSTR(ename, 'A', 1, 3) = 0;
```

```sql
-- Masking phone number: show last 4 digits / first 4 digits
```

```sql
SELECT LPAD(SUBSTR(phno, -4), LENGTH(phno), '$') FROM contact;
SELECT RPAD(SUBSTR(phno, 1, 4), LENGTH(phno), '@') FROM contact;
```

## 2. Numeric Single-Row Functions

| Function | Purpose | Examples & Results |
| --- | --- | --- |
| MOD(a, b) | Returns remainder of a / b | MOD(10, 5) → 0 • MOD(13, 5) → 3 • WHERE MOD(sal, 8) = 0 |
| POWER(b, e) | Returns b raised to e | POWER(2, 5) → 32 • POWER(2, 10) → 1024 |
| ROUND(n [, | Rounds to scale s | ROUND(32.5) → 33 • ROUND(27.8645, 2) → |
| s]) | (default 0 ). Negative s rounds left of decimal. | 27.86 ROUND(73258627.45, -3) → 73259000 |
| TRUNC(n [, | Truncates (cuts) without | TRUNC(32.7) → 32 • TRUNC(27.8645, 2) → |
| s]) | rounding. | 27.86 TRUNC(7358627.45, -3) → 7358000 |
| FLOOR(n) | Largest integer ≤ n | FLOOR(33.9) → 33 • FLOOR(-3.5) → -4 |
| CEIL(n) | Smallest integer ≥ n | CEIL(45.1) → 46 • CEIL(-4.5) → -4 |

## 3. Date & Format Conversion Functions

`SYSDATE` **/** `CURRENT_DATE` **/** `SYSTIMESTAMP` **:** Return current DB date (e.g., `21-JUL-2026` ),
session date, and full timestamp with fractional seconds & timezone ( `+05:30` ).
`ADD_MONTHS(date, ±n)` **:** Adds or subtracts `n` months ( `ADD_MONTHS(SYSDATE, 3)` ).
`MONTHS_BETWEEN(d1, d2)` **:** Returns exact number of months between two dates.
`LAST_DAY(date)` **:** Last date of that month (note: handwritten notes write `last_date()` ;
Oracle’s built-in name is `LAST_DAY()` ). Example: `LAST_DAY('21-FEB-24')` → `29-FEB-24` (leap
year).
`NEXT_DAY(date, 'DAY')` **:** Next future occurrence of the given weekday (e.g.,

```sql
NEXT_DAY(SYSDATE, 'MONDAY') ).
```

`EXTRACT(YEAR | MONTH | DAY FROM date)` **:** Extracts a numeric date component.
`TO_CHAR(date, 'format')` **:** Formats a date as text using format models: `YYYY` (2026), `YY`
(26), `YEAR` (TWENTY TWENTY SIX), `MON` (JUL), `MM` (07), `MONTH` (JULY), `DD` (22), `DAY`
(WEDNESDAY), `DY` (WED), `D` (day-of-week 1–7), `HH12` , `HH24` , `MI` , `SS` .

```sql
-- Calculate age in completed years
SELECT TRUNC(MONTHS_BETWEEN(SYSDATE, TO_DATE('28-NOV-2004', 'DD-MON-YYYY')) /
12) AS age FROM dual;
```

```sql
-- Employees hired in the same month as SMITH
SELECT * FROM emp
WHERE  TO_CHAR(hiredate, 'MM') IN (SELECT TO_CHAR(hiredate, 'MM') FROM emp WHERE
```

```sql
ename = 'SMITH');
```

```sql
-- Employees hired on Sunday (note: DAY output is right-padded with spaces in
```

```sql
Oracle!)
SELECT * FROM emp WHERE TO_CHAR(hiredate, 'DY') = 'SUN';   -- or:
TRIM(TO_CHAR(hiredate, 'DAY')) = 'SUNDAY'
```

## 4. Null-Handling Functions (NVL & NVL2)

`NVL(arg1, arg2)` **:** Prevents `NULL` side effects in arithmetic. If `arg1` is `NULL` , returns `arg2` ;
otherwise returns `arg1` .
`NVL2(arg1, arg2, arg3)` **:** If `arg1` is **NOT NULL**, executes `arg2` . If `arg1` is **NULL**, executes

```sql
arg3 .
```

```sql
-- Safe total compensation (KING: 5000 + NULL becomes 5000 + 0 = 5000)
```

```sql
SELECT ename, sal, comm, sal + NVL(comm, 0) AS total_pay FROM emp;
```

```sql
-- Bonus/penalty based on whether COMM exists
SELECT ename, sal, comm, NVL2(comm, sal - 500, sal + 1000) AS result FROM emp;
```

## 5. Pseudo-Columns (ROWID, ROWNUM) & Inline

## Subqueries

**Pseudo-columns** exist invisibly in every Oracle table and must be called explicitly:

`ROWID` **:** Unique, static **18-character physical address** assigned when a row is inserted.
Cannot be modified; fastest way to retrieve a record.
`ROWNUM` **:** **Dynamic** serial number assigned to result rows starting at `1` at execution time.
Because it is dynamic, `WHERE ROWNUM = 2` returns *no rows* — wrap it in an **inline subquery**
(inside `FROM` ) with an alias (e.g., `slno` ) to make it static!

```sql
-- First 3 rows work directly
SELECT * FROM emp WHERE ROWNUM <= 3;
```

```sql
-- Exact 4th row / Odd rows / Last 3 rows (inline subquery makes ROWNUM static)
SELECT * FROM (SELECT ROWNUM AS slno, emp.* FROM emp) WHERE slno = 4;
```

```sql
SELECT * FROM (SELECT ROWNUM AS slno, emp.* FROM emp) WHERE MOD(slno, 2) != 0;
SELECT * FROM (SELECT ROWNUM AS slno, emp.* FROM emp) WHERE slno > (SELECT
COUNT(*) - 3 FROM emp);
```

```sql
-- 3rd Highest Salary using Inline Subquery (3-step pattern, p. 175)
SELECT sal
FROM  (SELECT ROWNUM AS slno, sal
```

```sql
       FROM  (SELECT DISTINCT sal FROM emp ORDER BY sal DESC))
WHERE  slno = 3;
```

```sql
-- 2nd & 3rd Lowest Salary (change DESC to ASC, p. 176)
SELECT sal
FROM  (SELECT ROWNUM AS slno, sal
```

```sql
       FROM  (SELECT DISTINCT sal FROM emp ORDER BY sal ASC))
WHERE  slno IN (2, 3);
```

## 6. Set Operators & ESCAPE Character in LIKE

**Set operators** merge the result sets of two or more `SELECT` statements **vertically**. Three

mandatory rules apply: (1) **same number of columns**, (2) **compatible data types**, and (3)

**same column order**.

| Set Operator | Behavior | Duplicates |
| --- | --- | --- |
| UNION | Returns all rows from both queries. | Removes duplicates automatically. |
| UNION ALL | Returns all rows from both queries. | Keeps all duplicates. |
| INTERSECT | Returns only common rows present in both queries. | Distinct common rows. |
| MINUS | Returns rows in Query 1 that are not in Query 2. | Distinct remaining rows. |

### ESCAPE Character in LIKE

Used to treat wildcard characters ( `%` and `_` ) as **literal normal characters** during pattern
matching:

```sql
-- Instagram IDs containing a literal underscore '_'
SELECT * FROM instagram WHERE insta_id LIKE '%!_%' ESCAPE '!';
```

```sql
-- Starts with literal '_' / has at least two '_'
SELECT * FROM instagram WHERE insta_id LIKE '#_%'     ESCAPE '#';
```

```sql
SELECT * FROM instagram WHERE insta_id LIKE '%@_%%@_%' ESCAPE '@';
```

```sql
-- Contains literal '%' / contains two literal '%'
```

```sql
SELECT * FROM instagram WHERE insta_id LIKE '%@%%'     ESCAPE '@';
SELECT * FROM instagram WHERE insta_id LIKE '%b%%b%%'  ESCAPE 'b';
```

## 7. Types of Key Attributes

| Attribute Type | Definition | Examples |
| --- | --- | --- |
| 1. Key / Candidate | Attribute that uniquely identifei s a record in a | phone_no , mail_id , |
| Key | table. | aadhar , pan |
| 2. Non-Key | All attributes other than key attributes. | name , gender , dob |
| Attribute |  |  |
| 3. Prime Key | Candidate key chosen as the main primary identifei r. | phone_no |
| 4. Non-Prime Key | Remaining candidate keys not chosen as the primary key. | mail_id , aadhar , pan , passport |
| 5. Composite Key | Combination of 2+ non-key attributes uniquely identifying a row (used when no single key exists). | (name, age, dob, address) |
| 6. Super Key | The superset containing all key attributes. | {phone_no, mail_id, aadhar, ...} |
| 7. Foreign Key | Attribute referencing another entity’s key to form a relationship. | deptno (in EMP ) |

## 8. Functional Dependencies, Anomalies &

## Normalization

### Functional Dependencies (FD)

An FD `A → B` means knowing attribute `A` uniquely determines attribute `B` . Three types:

**Total (Full) FD (TFD):** A single key attribute determines all other attributes ( `EID → Ename,`

`Sal, DOB` ). *No redundancy, no anomaly.*

**Partial FD (PFD):** Part of a composite key (not the whole key) determines some attributes (e.g.,

`phone_no → cname, address` ). *Causes redundancy & anomaly.*

**Transitive FD (TrFD):** A non-key attribute depends on another non-key attribute ( `cid →`

`pincode → city` ). *Causes redundancy & anomaly.*

### Redundancy & DML Anomalies

**Redundancy** is unwanted repetition of data. **Anomalies** are side effects during DML operations:

**Insert Anomaly:** Cannot insert data without adding unrelated info (e.g., cannot add a course

until a student enrolls).

**Update Anomaly:** Same value must be updated in multiple rows; missing one causes

inconsistency.

**Delete Anomaly:** Deleting one row accidentally erases other needed info (e.g., deleting the last

student removes the course/trainer).

**1NF**

**2NF**

**3NF**

**BCNF (3.5NF)**

No dup / multi-val
1NF + No Partial FD
2NF + No Trans. FD
Every det. = superkey
Figure 4.1: Progression of normalization forms to eliminate redundancy and DML anomalies.

**Normalization** decomposes a large table into smaller tables to remove redundancy and anomalies by identifying functional dependencies. A table in **3NF** is practically considered

normalized.

**1NF:** No duplicate rows and no multi-valued cells (every cell holds a single atomic value).

**2NF:** Must satisfy 1NF + **no Partial FD** (decompose `(sid, cid) → (sname, cname)` into

```sql
Student(sid, sname) , Course(cid, cname) , Enroll(enroll_id, sid, cid) ).
```

**3NF:** Must satisfy 2NF + **no Transitive FD** (decompose `EMP(eid, ename, sal, dno, dname,`

```sql
loc) into EMP(eid, ename, sal, dno FK) and DEPT(dno, dname, loc) ).
```

**BCNF (3.5NF):** Stricter 3NF — must satisfy 3NF + **every determinant must be a**

**candidate/super key**.

## 9. Correlated Subqueries, EXISTS & Interview

## Comparison

In a **correlated subquery**, the outer and inner queries are **interdependent**. For every single
row produced by the outer query, the inner query executes separately using the outer row’s
column value via a join condition.

```sql
-- Employees earning more than their OWN department's average salary
SELECT ename FROM emp e1
```

```sql
WHERE  sal > (SELECT AVG(e2.sal) FROM emp e2 WHERE e1.deptno = e2.deptno);
```

```sql
-- Nth Maximum Salary (general formula: count distinct higher salaries = N - 1)
```

```sql
SELECT DISTINCT e1.sal FROM emp e1
WHERE  (SELECT COUNT(DISTINCT e2.sal) FROM emp e2 WHERE e2.sal > e1.sal) IN (3 -
1);
```

```sql
-- 1st, 3rd, 5th, 7th Maximum Salaries
SELECT e1.*, d1.loc
FROM   emp e1 JOIN dept d1 ON e1.deptno = d1.deptno
```

```sql
WHERE  (SELECT COUNT(DISTINCT e2.sal) FROM emp e2 WHERE e2.sal > e1.sal) IN (0,
2, 4, 6);
```

```sql
-- Nth Minimum Salary (flip '>' to '<')
SELECT DISTINCT e1.sal FROM emp e1
WHERE  (SELECT COUNT(DISTINCT e2.sal) FROM emp e2 WHERE e2.sal < e1.sal) IN (0,
```

```sql
1, 2);  -- 1st 3 min
```

```sql
-- EXISTS & NOT EXISTS (departments WITH / WITHOUT employees)
```

```sql
SELECT d.dname FROM dept d
WHERE  EXISTS (SELECT 1 FROM emp e WHERE e.deptno = d.deptno);
```

```sql
SELECT d.loc FROM dept d
WHERE  NOT EXISTS (SELECT 1 FROM emp e WHERE e.deptno = d.deptno);
```

### Mock Interview Question: Normal vs. Correlated Subquery

| Feature | Normal Subquery | Correlated Subquery |
| --- | --- | --- |
| Execution | Inner query executes fri st. | Outer query executes fri st. |
| Order |  |  |
| Dependency | Outer depends on inner; inner is independent. | Both outer and inner are interdependent. |
| Executions | Inner query executes once. | Inner query executes once per outer row. |
| Join Condition | Does not depend on an outer-inner join condition. | Always has a join condition linking outer & inner. |
