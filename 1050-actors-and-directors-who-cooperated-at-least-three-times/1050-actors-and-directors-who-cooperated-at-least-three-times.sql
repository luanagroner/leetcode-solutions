# Write your MySQL query statement below
SELECT actor_id, director_id FROM ActorDirector
GROUP BY CONCAT(actor_id,'-', director_id)
HAVING COUNT(CONCAT(actor_id,'-', director_id)) >= 3