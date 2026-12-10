SELECT customer_id,COUNT( visit_id) AS count_no_trans
FROM (SELECT customer_id,v.visit_id AS visit_id,transaction_id
    FROM Visits AS v
    LEFT JOIN Transactions AS t
    ON v.visit_id = t.visit_id) AS a
WHERE transaction_id IS NULL
GROUP BY customer_id
