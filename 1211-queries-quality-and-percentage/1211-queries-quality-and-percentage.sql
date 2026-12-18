SELECT a.query_name,ROUND(AVG(a.rating/a.position),2) AS quality, IFNULL(ROUND(((SELECT COUNT(b.result) FROM Queries AS b WHERE b.rating<3 AND b.query_name = a.query_name GROUP BY b.query_name)/COUNT(a.result))*100,2),0) AS poor_query_percentage
FROM Queries AS a
GROUP BY a.query_name