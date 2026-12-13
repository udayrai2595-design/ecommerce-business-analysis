-- Table: orders (the cleaned data, one row per order). Revenue counts Delivered orders only.
-- 1. Revenue, profit and margin by category
SELECT category,
       COUNT(*) AS orders,
       ROUND(SUM(quantity*unit_price_inr*(1-discount_pct)),0) AS net_revenue,
       ROUND(SUM(quantity*unit_price_inr*(1-discount_pct) - quantity*unit_cost_inr),0) AS gross_profit,
       ROUND(100.0*SUM(quantity*unit_price_inr*(1-discount_pct) - quantity*unit_cost_inr)
             / SUM(quantity*unit_price_inr*(1-discount_pct)),1) AS margin_pct
FROM orders WHERE order_status='Delivered'
GROUP BY category ORDER BY net_revenue DESC;

-- 2. Monthly revenue trend
SELECT strftime('%m', order_date) AS month,
       ROUND(SUM(quantity*unit_price_inr*(1-discount_pct)),0) AS net_revenue
FROM orders WHERE order_status='Delivered'
GROUP BY month ORDER BY month;

-- 3. Margin by discount level
SELECT discount_pct, COUNT(*) AS orders,
       ROUND(100.0*SUM(quantity*unit_price_inr*(1-discount_pct) - quantity*unit_cost_inr)
             / SUM(quantity*unit_price_inr*(1-discount_pct)),1) AS margin_pct
FROM orders WHERE order_status='Delivered'
GROUP BY discount_pct ORDER BY discount_pct;

-- 4. Return and cancellation rate by payment method
SELECT payment_method,
       ROUND(100.0*SUM(order_status='Returned')/COUNT(*),1) AS return_pct,
       ROUND(100.0*SUM(order_status='Cancelled')/COUNT(*),1) AS cancel_pct
FROM orders GROUP BY payment_method ORDER BY cancel_pct DESC;

-- 5. Top 10 customers by revenue
SELECT customer_id, COUNT(*) AS orders,
       ROUND(SUM(quantity*unit_price_inr*(1-discount_pct)),0) AS net_revenue
FROM orders WHERE order_status='Delivered'
GROUP BY customer_id ORDER BY net_revenue DESC LIMIT 10;
