select top 20 * from dbo.stg_online_retail


SELECT COUNT(*) AS repeated_pairs
FROM (
    SELECT Invoice, StockCode
    FROM dbo.stg_online_retail
    GROUP BY Invoice, StockCode
    HAVING COUNT(*) > 1
) AS x;




create table dbo.dim_date(
date_key int not null primary key
, full_date date not null
, year smallint not null
, quarter tinyint not null
, month tinyint not null
, month_name varchar(10) not null
, day_of_month tinyint not null
, day_name varchar(15) not null
, is_weekend bit not null
)


SELECT MIN(InvoiceDate), MAX(InvoiceDate) FROM dbo.stg_online_retail;

DECLARE @d   DATE = '2009-12-01';   -- first invoice date (from your MIN query)
DECLARE @end DATE = '2011-12-09';   -- last invoice date (from your MAX query)

WHILE @d <= @end
BEGIN
    INSERT INTO dbo.dim_date
        (date_key, full_date, year, quarter, month, month_name,
         day_of_month, day_name, is_weekend)
    VALUES (
        CONVERT(INT, FORMAT(@d, 'yyyyMMdd')),
        @d,
        YEAR(@d),
        DATEPART(QUARTER, @d),
        DATEPART(month,@d),                          -- month number
        DATENAME(MONTH, @d),
        datepart(DAY,@d),                          -- day of month
        DATENAME(weekday,@d),                          -- day name, e.g. Tuesday
        CASE WHEN DATENAME(WEEKDAY, @d) IN ('Saturday', 'Sunday') THEN 1 ELSE 0 END
    );
    SET @d = DATEADD(DAY, 1, @d);
END;



SELECT COUNT(*) FROM dbo.dim_customer;
SELECT COUNT(DISTINCT [Customer ID]) FROM dbo.stg_online_retail;


create table dbo.dim_product
(
	product_key int identity(1,1) primary key
	, stock_code nvarchar(20) not null
	, description nvarchar(200) null
)

SET IDENTITY_INSERT dbo.dim_product ON;
INSERT INTO dbo.dim_product (product_key, stock_code, description) VALUES (-1, 'Unknown', 'Unknown');
SET IDENTITY_INSERT dbo.dim_product OFF;

insert into dbo.dim_product(stock_code , description )
select stockcode, max(description )
from dbo.stg_online_retail 
group by StockCode

SELECT COUNT(*) FROM dbo.dim_customer;
SELECT COUNT(DISTINCT [Customer ID]) FROM dbo.stg_online_retail;
SELECT COUNT(*) FROM dbo.dim_product;
SELECT COUNT(DISTINCT StockCode) FROM dbo.stg_online_retail;


select top 20 * from dbo.stg_online_retail

select count(*) from(
select Invoice, StockCode  from dbo.stg_online_retail
group by Invoice, StockCode HAVING COUNT(*) > 1
order by Invoice, StockCode 
)x

SELECT COUNT(*) AS repeated_pairs
FROM (
    SELECT Invoice, StockCode
    FROM dbo.stg_online_retail
    GROUP BY Invoice, StockCode
    HAVING COUNT(*) > 1
) AS x;

-- 42641
--Write one sentence: ""One row per invoice line, meaning one product entry on a sales invoice, as recorded in the Online Retail II transaction file."."


SELECT * FROM dbo.stg_online_retail
WHERE Invoice = '489517' AND StockCode = '84951A';

SELECT SUM(times - 1) AS extra_rows
FROM (
    SELECT COUNT(*) AS times
    FROM dbo.stg_online_retail
    GROUP BY Invoice, StockCode
    HAVING COUNT(*) > 1
) AS x;


create table dbo.dim_date(
date_key int not null primary key
, full_date date not null
, year smallint not null
, quarter tinyint not null
, month tinyint not null
, month_name varchar(10) not null
, day_of_month tinyint not null
, day_name varchar(15) not null
, is_weekend bit not null
)


SELECT MIN(InvoiceDate), MAX(InvoiceDate) FROM dbo.stg_online_retail;

DECLARE @d   DATE = '2009-12-01';   -- first invoice date (from your MIN query)
DECLARE @end DATE = '2011-12-09';   -- last invoice date (from your MAX query)

WHILE @d <= @end
BEGIN
    INSERT INTO dbo.dim_date
        (date_key, full_date, year, quarter, month, month_name,
         day_of_month, day_name, is_weekend)
    VALUES (
        CONVERT(INT, FORMAT(@d, 'yyyyMMdd')),
        @d,
        YEAR(@d),
        DATEPART(QUARTER, @d),
        DATEPART(month,@d),                          -- month number
        DATENAME(MONTH, @d),
        datepart(DAY,@d),                          -- day of month
        DATENAME(weekday,@d),                          -- day name, e.g. Tuesday
        CASE WHEN DATENAME(WEEKDAY, @d) IN ('Saturday', 'Sunday') THEN 1 ELSE 0 END
    );
    SET @d = DATEADD(DAY, 1, @d);
END;


SELECT TOP 7 full_date, day_name, is_weekend FROM dbo.dim_date ORDER BY full_date;




SELECT COUNT(*) FROM dbo.dim_date;



create table dbo.dim_customer
(
	customer_key INT IDENTITY(1,1) PRIMARY KEY
	, customer_id int NULL
	, country nvarchar(50) not null
)


SET IDENTITY_INSERT dbo.dim_customer ON;
INSERT INTO dbo.dim_customer (customer_key, customer_id, country) VALUES (-1, NULL, 'Unknown');
SET IDENTITY_INSERT dbo.dim_customer OFF;


INSERT INTO dbo.dim_customer (customer_id, country)
SELECT CAST([Customer ID] AS INT), max([Country])
FROM dbo.stg_online_retail
WHERE [Customer ID] IS not null
GROUP BY [Customer ID];

SELECT COUNT(*) FROM dbo.dim_customer;
SELECT COUNT(DISTINCT [Customer ID]) FROM dbo.stg_online_retail;


create table dbo.dim_product
(
	product_key int identity(1,1) primary key
	, stock_code nvarchar(20) not null
	, description nvarchar(200) null
)

SET IDENTITY_INSERT dbo.dim_product ON;
INSERT INTO dbo.dim_product (product_key, stock_code, description) VALUES (-1, 'Unknown', 'Unknown');
SET IDENTITY_INSERT dbo.dim_product OFF;

insert into dbo.dim_product(stock_code , description )
select stockcode, max(description )
from dbo.stg_online_retail 
group by StockCode

SELECT COUNT(*) FROM dbo.dim_customer;
SELECT COUNT(DISTINCT [Customer ID]) FROM dbo.stg_online_retail;
SELECT COUNT(*) FROM dbo.dim_product;
SELECT COUNT(DISTINCT StockCode) FROM dbo.stg_online_retail;



create table dbo.fact_sales
(
	sales_key int identity(1,1) primary key
	, invoice_no varchar(20) not null
	, line_no smallint not null
	, date_key int FOREIGN key REFERENCES  dbo.dim_date(date_key) not null
	, customer_key int FOREIGN key REFERENCES  dbo.dim_customer(customer_key) not null
	, product_key int FOREIGN key REFERENCES  dbo.dim_product(product_key)  not null
	, quantity int not null
	, unit_price decimal(8,3) not null
	, sales_amount decimal(10,3) not null
)

	SELECT MAX(Price), MIN(Price) FROM dbo.stg_online_retail;
	SELECT MAX(lines) FROM (SELECT COUNT(*) AS lines FROM dbo.stg_online_retail GROUP BY Invoice) AS x;




	INSERT INTO dbo.fact_sales
    (invoice_no, line_no, date_key, customer_key, product_key,
     quantity, unit_price, sales_amount)
SELECT
    s.Invoice,
    ROW_NUMBER() OVER (PARTITION BY s.Invoice ORDER BY s.StockCode),
    CONVERT(INT, CONVERT(CHAR(8), s.InvoiceDate, 112)),
    isnull(c.customer_key, -1),
    p.product_key,
    s.Quantity,
    s.Price,
    s.Quantity * s.Price
FROM dbo.stg_online_retail AS s
left JOIN dbo.dim_customer AS c
    ON c.customer_id = CAST(s.[Customer ID] AS INT)
inner JOIN dbo.dim_product AS p
    ON p.stock_code = s.StockCode;

