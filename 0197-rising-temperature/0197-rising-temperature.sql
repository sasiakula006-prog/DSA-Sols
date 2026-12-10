SELECT w.id as Id  
FROM Weather AS w
WHERE w.temperature > (SELECT p.temperature FROM Weather AS p WHERE DATEDIFF(w.recordDate,p.recordDate)=1);
