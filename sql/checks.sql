

SELECT TOP 7 full_date, day_name, is_weekend FROM dbo.dim_date ORDER BY full_date;




SELECT COUNT(*) FROM dbo.dim_date;

SELECT MAX(Price), MIN(Price) FROM dbo.stg_online_retail;
SELECT MAX(lines) FROM (SELECT COUNT(*) AS lines FROM dbo.stg_online_retail GROUP BY Invoice) AS x;

	SELECT COUNT(*) FROM dbo.fact_sales;                          -- must be 1,067,371
SELECT COUNT(*) FROM dbo.fact_sales WHERE customer_key = -1;  -- must be 243,007

SELECT COUNT(*) FROM (
    SELECT invoice_no, line_no FROM dbo.fact_sales
    GROUP BY invoice_no, line_no HAVING COUNT(*) > 1
) AS x;                                                        -- must be 0