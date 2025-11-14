SELECT 
    c.name AS customer_name,
    o.id AS order_id,
    o.order_date,
    p.name AS product_name,
    oi.quantity,
    p.price,
    o.total_amount
FROM orders o
JOIN customers c ON o.customer_id = c.id
JOIN order_items oi ON o.id = oi.order_id
JOIN products p ON oi.product_id = p.id
ORDER BY o.order_date;
