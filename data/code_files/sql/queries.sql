-- Sample: Common SQL patterns

-- Paginated select
SELECT * FROM users
ORDER BY created_at DESC
LIMIT 10 OFFSET 0;

-- Aggregation with group by
SELECT department, COUNT(*) AS total, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;

-- Join example
SELECT o.id, u.name, o.total
FROM orders o
JOIN users u ON o.user_id = u.id
WHERE o.status = 'completed';
