# Write your MySQL query statement below
Select Employee2.name AS Employee FROM Employee
JOIN Employee as Employee2
ON Employee.id = Employee2.managerId
WHERE Employee2.salary>Employee.salary 