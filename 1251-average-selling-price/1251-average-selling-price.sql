# Write your MySQL query statement below
SELECT Prices.product_id,  
    CASE 
        WHEN SUM(units) IS NULL OR SUM(units)=0 THEN 0
        ELSE ROUND(SUM(price * units) / SUM(units), 2)
    END AS average_price 
    FROM Prices
    LEFT JOIN UnitsSold ON Prices.product_id = UnitsSold.product_id
     AND purchase_date >= start_date 
     AND purchase_date <= end_date 
    GROUP BY Prices.product_id
