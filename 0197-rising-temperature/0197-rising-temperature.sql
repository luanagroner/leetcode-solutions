# Write your MySQL query statement below
WITH tabela_temporaria as 
(SELECT id, recordDate, temperature, LAG(temperature) OVER(ORDER BY recordDate) as temperatura_anterior, LAG(recordDate) OVER(ORDER BY recordDate) as data_anterior
FROM Weather)
SELECT id as Id 
FROM tabela_temporaria
WHERE temperature - temperatura_anterior > 0 and DATEDIFF(recordDate, data_anterior) = 1