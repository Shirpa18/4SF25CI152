CREATE TABLE Employee (
    ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Department VARCHAR(50),
    Salary INT
);


INSERT INTO Employee VALUES
(1, 'Disha', 'IT', 60000),
(2, 'Shirpa', 'Retail', 45000),
(3, 'Ritika', 'IT', 75000),
(4, 'Bipul', 'Finance', 55000),
(5, 'Abhishek', 'HR', 50000);


SELECT * FROM Employee;


SELECT DISTINCT Department
FROM Employee;


SELECT *
FROM Employee
WHERE Salary > 50000;


SELECT *
FROM Employee
WHERE Department = 'IT';


SELECT *
FROM Employee
WHERE Salary BETWEEN 40000 AND 60000;


SELECT *
FROM Employee
WHERE Department IN ('IT', 'HR');


SELECT *
FROM Employee
ORDER BY Salary DESC;


SELECT *
FROM Employee
WHERE Department = 'IT'
AND Salary > 50000;


SELECT *
FROM Employee
WHERE Department = 'IT'
OR Department = 'HR';


SELECT *
FROM Employee
WHERE NOT Department = 'HR';