---
title: "Aggregate Functions, Grouping, Subqueries & Joins"
source_file: "SQLPart2FunctionsGroupingSubqueriesandJoins.pdf"
total_pages: 10
---

# Aggregate Functions, Grouping, Subqueries & Joins

## 1. Functions Overview & Multi-Row (Aggregate)

## Functions

A **function** is a named block of code that performs a specific task. SQL functions fall into two
groups: **User-Defined Functions** and **Pre-Defined (Built-in) Functions**. Pre-defined
functions split into:

**Single-Row Functions (30+):** *n* inputs → *n* outputs (1 input produces 1 output; covered in Part

4).

**Multi-Row / Aggregate / Group Functions (5):** *n* inputs → **1 output**.

| Function |  | Accepted Data Types | Behavior & Characteristics |
| --- | --- | --- | --- |
| MAX(col) |  | NUMBER , DATE , CHAR/VARCHAR | Returns maximum value (ignores NULL ). |
| MIN(col) |  | NUMBER , DATE , CHAR/VARCHAR | Returns minimum value (ignores NULL ). |
| SUM(col) |  | NUMBER only | Returns total sum of non-null values. |
| AVG(col) |  | NUMBER only | Returns arithmetic average of non-null values. |
| COUNT(col | / | All data types | Returns count of non-null values; only aggregate |
| *) |  |  | that accepts * . |

### Five Rules of Multi-Row Functions (MRF)

1. Accept **only 1 argument** ( `SUM(sal, comm)` is invalid).
2. Inside `SELECT` , you **cannot** mix a plain column/expression with an MRF unless it is in `GROUP BY`
( `SELECT SUM(comm), ename` is invalid).
3. MRFs **cannot** be used inside a `WHERE` clause.
4. MRFs **ignore** `NULL` **values** (for salaries `1000, NULL, 2000, NULL, 3000` , `SUM(sal) = 6000`
and `COUNT(sal) = 3` ).
5. `COUNT(*)` is the only MRF that accepts `*` ( `MAX(*)` , `MIN(*)` , `AVG(*)` , `SUM(*)` are all invalid).

```sql
-- Max, min, and total salary given to CLERKs
SELECT MAX(sal), MIN(sal), SUM(sal) FROM emp WHERE job = 'CLERK';
```

```sql
-- Number of DISTINCT jobs available in EMP (use DISTINCT inside COUNT!)
SELECT COUNT(DISTINCT job) FROM emp;
```

## 2. GROUP BY Clause & SQL Execution Order

`GROUP BY` groups rows that share the same column value(s) or expression. It executes **row-**

**by-row** to form buckets. When using `GROUP BY` , the `SELECT` list may contain **only group** **functions or the GROUP BY expression(s)**.

**1. FROM**

**2. WHERE**

**3. GROUP BY**

**4. HAVING**

**5. SELECT**

**6. ORDER**

table(s)
row-by-row
row-by-row
grp-by-grp
grp-by-grp
ASC/DESC
Figure 2.1: Logical execution order of SQL clauses in a grouped query.

```sql
-- 1. Number of employees in each deptno
SELECT COUNT(*), deptno FROM emp GROUP BY deptno;
```

```sql
-- 2. Number of employees in each job
SELECT COUNT(*), job FROM emp GROUP BY job;
```

```sql
-- 3. Max and min salary per dept for employees getting commission
SELECT MAX(sal), MIN(sal), deptno
FROM   emp
```

```sql
WHERE  comm IS NOT NULL
GROUP BY deptno;
```

```sql
-- 4. Number of CLERKs in each deptno
```

```sql
SELECT COUNT(*), deptno FROM emp WHERE job = 'CLERK' GROUP BY deptno;
```

```sql
-- 5. Employees hired in 1981 in each job
```

```sql
SELECT COUNT(*), job
FROM   emp
WHERE  hiredate BETWEEN '01-JAN-1981' AND '31-DEC-1981'
```

```sql
GROUP BY job;
```

```sql
-- 6. Frequency of each salary & count per (job, deptno)
```

```sql
SELECT COUNT(*), sal FROM emp GROUP BY sal;
SELECT COUNT(*), job, deptno FROM emp GROUP BY job, deptno;
```

## 3. HAVING Clause & WHERE vs. HAVING Comparison

`HAVING` filters **groups** created by `GROUP BY` . It executes **group-by-group** and accepts multi-
row (aggregate) conditions.

```sql
-- 1. Depts with at least 2 employees
SELECT COUNT(*), deptno FROM emp GROUP BY deptno HAVING COUNT(*) >= 2;
```

```sql
-- 2. Depts where max salary > 2000
SELECT COUNT(*), deptno FROM emp GROUP BY deptno HAVING MAX(sal) > 2000;
```

```sql
-- 3. Jobs with total salary < 10000
SELECT MAX(sal), MIN(sal), job FROM emp GROUP BY job HAVING SUM(sal) < 10000;
```

```sql
-- 4. Deptno having at least 2 CLERKs
SELECT deptno FROM emp WHERE job = 'CLERK' GROUP BY deptno HAVING COUNT(*) >= 2;
```

```sql
-- 5. Jobs having >= 2 employees earning > 1300
SELECT job FROM emp WHERE sal > 1300 GROUP BY job HAVING COUNT(*) >= 2;
```

```sql
-- 6. Salaries unique (COUNT=1), repeated (COUNT>1), or repeated exactly twice
SELECT sal FROM emp GROUP BY sal HAVING COUNT(*) = 1;
SELECT sal FROM emp GROUP BY sal HAVING COUNT(*) > 1;
```

```sql
SELECT hiredate FROM emp GROUP BY hiredate HAVING COUNT(*) = 2;
```

### Interview Question: WHERE vs. HAVING

| Feature | WHERE Clause | HAVING Clause |
| --- | --- | --- |
| Purpose | Filters individual rows / records. | Filters groups. |
| Execution | Row-by-row (before GROUP BY ). | Group-by-group (after GROUP BY ). |
| Multi-Row | Cannot accept multi-row functions. | Accepts multi-row functions. |
| Functions |  |  |
| GROUP BY | Not mandatory. | Typically used with GROUP BY |
| Required? |  | (mandatory in class notes). |

## 4. ORDER BY Clause (ASC & DESC)

`ORDER BY` sorts the final result set. It always executes **last (step 6)**. Default order is

**ascending (** `ASC` **)**; to sort descending, the `DESC` keyword is mandatory. Aliases defined in

`SELECT` *can* be used in `ORDER BY` .

```sql
-- Ascending (default) and Descending
SELECT ename FROM emp ORDER BY ename ASC;   -- same as: ORDER BY ename;
```

```sql
SELECT ename FROM emp ORDER BY ename DESC;
```

```sql
-- Full 6-clause query: jobs with sum(sal)<10000 and avg(sal)>1500, sorted by
```

```sql
count DESC
SELECT COUNT(*) AS no_of_emp, job
FROM   emp
```

```sql
GROUP BY job
HAVING SUM(sal) < 10000 AND AVG(sal) > 1500
ORDER BY no_of_emp DESC;   -- or: ORDER BY COUNT(*) DESC;
```

## 5. Subqueries: Single-Row, Multi-Row, ALL & ANY

A **subquery** (inner query) is a query written inside another query (outer query). In a **normal**

**subquery**, the inner query executes **first (once)**, and its output feeds the outer query. We use

subqueries in two cases:

**Case (i) — Unknown Present:** Filter depends on a value not given directly (e.g., “salary more

than Allen’s salary”).

**Case (ii) — Different Tables:** Data to display is in table T1, while the filter condition is in table

T2 (e.g., display `dname` from `DEPT` where `ename = 'ALLEN'` in `EMP` ).

```sql
-- Case (i): Employees earning more than ALLEN
SELECT ename FROM emp
```

```sql
WHERE  sal > (SELECT sal FROM emp WHERE ename = 'ALLEN');
```

```sql
-- Case (i): Hired after SMITH but before ADAMS
```

```sql
SELECT * FROM emp
WHERE  hiredate > (SELECT hiredate FROM emp WHERE ename = 'SMITH')
  AND  hiredate < (SELECT hiredate FROM emp WHERE ename = 'ADAMS');
```

```sql
-- Case (ii): Dept name of ALLEN (data in DEPT, condition in EMP)
SELECT dname FROM dept
```

```sql
WHERE  deptno = (SELECT deptno FROM emp WHERE ename = 'ALLEN');
```

```sql
-- Case (ii): Name and salary of employees working in CHICAGO
SELECT ename, sal FROM emp
```

```sql
WHERE  deptno = (SELECT deptno FROM dept WHERE loc = 'CHICAGO');
```

### Single-Row vs. Multi-Row Subqueries

| Type | Rows Returned | Operators Allowed & Example |
| --- | --- | --- |
| Single-Row | Exactly 1 value | Normal relational operators ( = , != , < , |
| Subquery |  | > , <= , >= ). Returning >1 row raises single-row subquery returns more than one row. |
| Multi-Row | More than 1 value | Only special/subquery operators: IN , NOT |
| Subquery |  | IN , ALL , ANY . |

`ALL` **Operator:** Written with a relational operator ( `> ALL` , `< ALL` ). Returns `TRUE` only if **every**
value returned by the subquery satisfies the condition ( `> ALL` means greater than the
maximum).
`ANY` **Operator:** Written with a relational operator ( `> ANY` , `< ANY` ). Returns `TRUE` if **at least**

**one** value returned by the subquery satisfies the condition ( `> ANY` means greater than the

minimum).

```sql
-- Dept names of CLERKs (multi-row -> must use IN)
```

```sql
SELECT dname FROM dept WHERE deptno IN (SELECT deptno FROM emp WHERE job =
'CLERK');
```

```sql
-- Earning more than ALL employees in dept 20
```

```sql
SELECT ename FROM emp WHERE sal > ALL (SELECT sal FROM emp WHERE deptno = 20);
```

```sql
-- Earning more than ANY employee in dept 20
```

```sql
SELECT ename FROM emp WHERE sal > ANY (SELECT sal FROM emp WHERE deptno = 20);
```

## 6. Nested Subqueries & Nth Max / Min Salary Patterns

A **nested subquery** is a subquery written inside another subquery (Oracle supports up to **255**

**levels** of nested subqueries in a `WHERE` clause).

```sql
-- 1st Max Salary & employee earning it
SELECT ename FROM emp WHERE sal IN (SELECT MAX(sal) FROM emp);
```

```sql
-- 2nd Max Salary
SELECT MAX(sal) FROM emp
```

```sql
WHERE  sal < (SELECT MAX(sal) FROM emp);
```

```sql
-- 3rd Max Salary
```

```sql
SELECT MAX(sal) FROM emp
WHERE  sal < (SELECT MAX(sal) FROM emp
              WHERE  sal < (SELECT MAX(sal) FROM emp));
```

```sql
-- Details of employees earning 2nd Max Salary
SELECT * FROM emp
WHERE  sal IN (SELECT MAX(sal) FROM emp
```

```sql
               WHERE  sal < (SELECT MAX(sal) FROM emp));
```

```sql
-- 2nd Min Salary
```

```sql
SELECT MIN(sal) FROM emp
WHERE  sal > (SELECT MIN(sal) FROM emp);
```

```sql
-- 2nd Max Salary within deptno 10
SELECT MAX(sal) FROM emp
WHERE  deptno = 10
```

```sql
  AND  sal < (SELECT MAX(sal) FROM emp WHERE deptno = 10);
```

```sql
-- Dept name of employee earning 2nd max or 2nd min salary
SELECT * FROM emp
```

```sql
WHERE  sal IN (SELECT MAX(sal) FROM emp WHERE sal < (SELECT MAX(sal) FROM emp))
   OR  sal IN (SELECT MIN(sal) FROM emp WHERE sal > (SELECT MIN(sal) FROM emp));
```

## 7. Employee–Manager Subqueries & Practice Test

In `EMP` , the `MGR` column stores the `EMPNO` of the employee’s reporting manager:

**Finding an employee’s manager (upward lookup):** Outer uses `WHERE empno IN (SELECT`

```sql
mgr FROM emp WHERE ...) .
```

**Finding employees reporting to a manager (downward lookup):** Outer uses `WHERE mgr`

```sql
IN (SELECT empno FROM emp WHERE ...) .
```

```sql
-- ALLEN's reporting manager's name
SELECT ename FROM emp
```

```sql
WHERE  empno IN (SELECT mgr FROM emp WHERE ename = 'ALLEN');
```

```sql
-- Dept name of SMITH's manager
```

```sql
SELECT dname FROM dept
WHERE  deptno IN (SELECT deptno FROM emp
                  WHERE  empno IN (SELECT mgr FROM emp WHERE ename = 'SMITH'));
```

```sql
-- MILLER's manager's manager (2 hops up)
SELECT ename FROM emp
WHERE  empno IN (SELECT mgr FROM emp
```

```sql
                 WHERE  empno IN (SELECT mgr FROM emp WHERE ename = 'MILLER'));
```

```sql
-- Employees reporting to KING (downward)
```

```sql
SELECT ename FROM emp
WHERE  mgr IN (SELECT empno FROM emp WHERE ename = 'KING');
```

```sql
-- Employees reporting to BLAKE's manager (peers of BLAKE)
SELECT ename FROM emp
WHERE  mgr IN (SELECT mgr FROM emp WHERE ename = 'BLAKE');
```

### Practice Test Highlights (27/06/2026, Source pp. 97–99)

```sql
-- Q1: Deptno & avg sal where sal > 1000, loc = 'NEW YORK', and avg(sal) > dept
```

```sql
30 avg
SELECT deptno, AVG(sal) FROM emp
WHERE  sal > 1000 AND deptno IN (SELECT deptno FROM dept WHERE loc = 'NEW YORK')
GROUP BY deptno
```

```sql
HAVING AVG(sal) > (SELECT AVG(sal) FROM emp WHERE deptno = 30);
```

```sql
-- Q2: Job & sum(sal) in SALES with comm not null, sum(sal) > total sal of all
```

```sql
CLERKs
SELECT job, SUM(sal) FROM emp
WHERE  deptno IN (SELECT deptno FROM dept WHERE dname = 'SALES') AND comm IS NOT
```

```sql
NULL
GROUP BY job
HAVING SUM(sal) > (SELECT SUM(sal) FROM emp WHERE job = 'CLERK');
```

```sql
-- Q3: Deptno & count not in CHICAGO, sal 1000..4000, count > dept 10 count
SELECT deptno, COUNT(*) FROM emp
```

```sql
WHERE  deptno NOT IN (SELECT deptno FROM dept WHERE loc = 'CHICAGO')
  AND  sal BETWEEN 1000 AND 4000
GROUP BY deptno
HAVING COUNT(*) > (SELECT COUNT(*) FROM emp WHERE deptno = 10);
```

## 8. Joins (Cross, Inner, Outer, Natural & Self Joins)

A **Join** retrieves data from **multiple tables simultaneously**. ANSI stands for *American*
*National Standards Institute*. Below are the 5 join types comparing **Oracle** and **ANSI** syntax:

**INNER JOIN** **LEFT OUTER** **RIGHT OUTER** **FULL OUTER**

Figure 2.2: Venn representation of Inner, Left Outer, Right Outer, and Full Outer Joins.

| Join Type | Result Returned |  | Oracle Syntax |  |  |  | ANSI Syntax |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cartesian / | Every row of T1 paired with |  | FROM emp, dept; |  |  |  |  | FROM emp CROSS |  |  |
| Cross | every row of T2. Rows = T1 × T2 ; Cols = C1 + C2 . |  |  |  |  |  | JOIN dept; |  |  |  |
| Inner / Equi | Only matched rows satisfying the join condition. Unmatched/NULL rows omitted. |  | FROM emp, dept WHERE emp.deptno dept.deptno; | = |  |  | JOIN dept ON emp.deptno = dept.deptno; | FROM emp [INNER] |  |  |
| Left Outer | All rows from left table + matched from right (else NULL ). |  | WHERE emp.deptno = dept.deptno(+); |  |  |  | [OUTER] JOIN ON ...; | FROM emp LEFT | dept |  |
| Right Outer | All rows from right table + matched from left (else NULL ). |  | WHERE emp.deptno(+) = dept.deptno; |  |  |  | [OUTER] JOIN ON ...; | FROM emp RIGHT | dept |  |
| Full Outer | All rows from both tables; unmatched columns fliled with NULL . |  | Not supported natively |  |  |  | [OUTER] JOIN ON ...; | FROM emp FULL | dept |  |
| Natural Join | Common column & type → behaves as INNER. No common column → behaves as CROSS. |  | Not supported natively |  |  |  | JOIN dept; | FROM emp NATURAL |  |  |
| Self Join | Joins a table to itself using aliases (e.g., employee & manager in EMP ). |  | FROM emp e1, emp e2 WHERE e1.mgr = e2.empno; |  |  |  | emp e2 ON e1.mgr = e2.empno; | FROM emp e1 JOIN |  |  |

**Avoiding Ambiguous Column Errors:** When both joined tables share a column name (like

`deptno` ), always prefix it with the table name or alias (e.g., `emp.deptno` , `e1.ename` ).
Otherwise Oracle raises *column ambiguously defined*.

```sql
-- Self Join: Employee name, salary, manager name, manager salary where emp
earns more than mgr
```

```sql
SELECT e1.ename, e1.sal, e2.ename AS mgr_name, e2.sal AS mgr_sal
FROM   emp e1 JOIN emp e2
  ON   e1.mgr = e2.empno
```

```sql
WHERE  e1.sal > e2.sal;
```

```sql
-- Inner Join + Subquery: Employees reporting to KING with their dept name
SELECT e.ename, d.dname
```

```sql
FROM   emp e JOIN dept d ON e.deptno = d.deptno
WHERE  e.mgr IN (SELECT empno FROM emp WHERE ename = 'KING');
```

## 9. Multi-Table Joins & HR Schema Queries

**Golden Rule:** To join **N tables**, you need a minimum of **N − 1 join conditions**. *(Note: In*

*standard ANSI SQL, always write* `JOIN` *— not* `SELF JOIN` *— when joining a table to itself.)*

```sql
-- 4-Table Join (Oracle syntax): emp name, emp dept, mgr name, mgr dept where
emp sal > 2000
SELECT e1.ename, d1.dname AS emp_dept, e2.ename AS mgr_name, d2.dname AS
```

```sql
mgr_dept
FROM   emp e1, emp e2, dept d1, dept d2
WHERE  e1.mgr = e2.empno
```

```sql
  AND  e1.deptno = d1.deptno
  AND  e2.deptno = d2.deptno
  AND  e1.sal > 2000;
```

```sql
-- 4-Table Join (ANSI syntax): emp name, mgr name, emp loc, mgr loc
SELECT e1.ename, e2.ename AS mgr_name, d1.loc AS emp_loc, d2.loc AS mgr_loc
FROM   emp e1
```

```sql
  JOIN emp e2  ON e1.mgr = e2.empno
  JOIN dept d1 ON e1.deptno = d1.deptno
  JOIN dept d2 ON e2.deptno = d2.deptno;
```

```sql
-- HR Schema 5-Table Join: employee full name and region name
SELECT e.first_name || ' ' || e.last_name AS full_name, r.region_name
```

```sql
FROM   employees e
  JOIN departments d ON e.department_id = d.department_id
  JOIN locations l   ON d.location_id   = l.location_id
```

```sql
  JOIN countries c   ON l.country_id    = c.country_id
  JOIN regions r     ON c.region_id     = r.region_id;
```
