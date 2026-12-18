SELECT a.project_id,ROUND(SUM(b.experience_years)/COUNT(a.employee_id),2) AS average_years
FROM Project AS a
LEFT JOIN Employee AS b
ON a.employee_id = b.employee_id
GROUP BY a.project_id;