# Write your MySQL query statement below
SELECT DISTINCT num AS ConsecutiveNums
FROM (SELECT num,
           LEAD(num, 1) OVER (ORDER BY id) AS proximo,
           LEAD(num, 2) OVER (ORDER BY id) AS terceiro
    FROM Logs) AS subquery
WHERE num = proximo AND proximo = terceiro
