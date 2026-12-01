USE SehaProducts;
GO

-- 1. حذف الجدول 
IF OBJECT_ID('dbo.clean_products', 'U') IS NOT NULL
    DROP TABLE dbo.clean_products;
GO

-- 2. إنشاء الجدول 
CREATE TABLE dbo.clean_products (
    product_id INT IDENTITY(1,1) PRIMARY KEY,
    source_name NVARCHAR(100) NOT NULL,
    product_name NVARCHAR(500) NOT NULL,
    brand NVARCHAR(100) NULL,
    category NVARCHAR(100) NULL,
    current_price DECIMAL(10, 2) NULL,
    old_price DECIMAL(10, 2) NULL,
    discount_percentage DECIMAL(6, 2) NULL,
    is_available BIT NULL,
    scraping_date DATE NOT NULL
);
GO

-- 3. تنظيف البيانات  
INSERT INTO dbo.clean_products (
    source_name,
    product_name,
    brand,
    category,
    current_price,
    old_price,
    discount_percentage,
    is_available,
    scraping_date
)
SELECT
    COALESCE(NULLIF(LTRIM(RTRIM(Source)), ''), 'Seha') AS source_name,
    LTRIM(RTRIM(Product_Name)) AS product_name,
    NULLIF(LTRIM(RTRIM(Brand)), '') AS brand,
    NULLIF(LTRIM(RTRIM(Category)), '') AS category,
    CAST(Price AS DECIMAL(10, 2)) AS current_price,
    CASE 
        WHEN Old_Price IS NOT NULL AND Old_Price > 0 THEN CAST(Old_Price AS DECIMAL(10, 2))
        ELSE NULL 
    END AS old_price,
    CASE 
        WHEN Discount_Percentage IS NOT NULL THEN CAST(ABS(Discount_Percentage) AS DECIMAL(6, 2))
        ELSE NULL 
    END AS discount_percentage,
    Availability AS is_available,
    Scraping_Date AS scraping_date
FROM dbo.seha_products
WHERE Product_Name IS NOT NULL 
  AND LTRIM(RTRIM(Product_Name)) <> '';
GO




IF OBJECT_ID('dbo.vw_products_dashboard', 'V') IS NOT NULL
    DROP VIEW dbo.vw_products_dashboard;
GO

CREATE VIEW dbo.vw_products_dashboard AS
SELECT
    product_id,
    source_name,
    product_name,
    COALESCE(brand, 'Unknown') AS brand,
    COALESCE(category, 'Uncategorized') AS category,
    current_price,
    old_price,
    CASE 
        WHEN old_price IS NOT NULL AND current_price IS NOT NULL AND old_price > current_price
        THEN CAST(old_price - current_price AS DECIMAL(10, 2))
        ELSE CAST(0.00 AS DECIMAL(10, 2))
    END AS discount_amount,
    COALESCE(
        discount_percentage,
        CASE 
            WHEN old_price IS NOT NULL AND old_price > 0 AND current_price IS NOT NULL AND old_price > current_price
            THEN CAST(ROUND(((old_price - current_price) / old_price) * 100, 2) AS DECIMAL(6, 2))
            ELSE CAST(0.00 AS DECIMAL(6, 2))
        END
    ) AS final_discount_pct,
    CASE 
        WHEN old_price IS NOT NULL AND current_price IS NOT NULL AND old_price > current_price 
        THEN 'On Discount'
        ELSE 'Regular Price'
    END AS pricing_status,
    CASE 
        WHEN is_available = 1 THEN 'Available'
        ELSE 'Out of Stock'
    END AS availability_status,
    scraping_date
FROM dbo.clean_products;
GO


IF OBJECT_ID('dbo.vw_products_dashboard', 'V') IS NOT NULL
    DROP VIEW dbo.vw_products_dashboard;
GO

CREATE VIEW dbo.vw_products_dashboard AS
SELECT
    product_id,
    source_name,
    product_name,
    COALESCE(brand, 'Unknown') AS brand,
    COALESCE(category, 'Uncategorized') AS category,
    current_price,
    old_price,
    CASE 
        WHEN old_price IS NOT NULL AND current_price IS NOT NULL AND old_price > current_price
        THEN CAST(old_price - current_price AS DECIMAL(10, 2))
        ELSE CAST(0.00 AS DECIMAL(10, 2))
    END AS discount_amount,
    COALESCE(
        discount_percentage,
        CASE 
            WHEN old_price IS NOT NULL AND old_price > 0 AND current_price IS NOT NULL AND old_price > current_price
            THEN CAST(ROUND(((old_price - current_price) / old_price) * 100, 2) AS DECIMAL(6, 2))
            ELSE CAST(0.00 AS DECIMAL(6, 2))
        END
    ) AS final_discount_pct,
    CASE 
        WHEN old_price IS NOT NULL AND current_price IS NOT NULL AND old_price > current_price 
        THEN 'On Discount'
        ELSE 'Regular Price'
    END AS pricing_status,
    CASE 
        WHEN is_available = 1 THEN 'In Stock'
        ELSE 'Out of Stock'
    END AS availability_status,
    scraping_date
FROM dbo.clean_products;
GO


SELECT TOP 10 * FROM dbo.vw_products_dashboard;