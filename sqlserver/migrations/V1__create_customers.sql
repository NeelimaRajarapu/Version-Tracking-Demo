IF OBJECT_ID('dbo.customers','U') IS NOT NULL DROP TABLE dbo.customers;
CREATE TABLE dbo.customers (
  customer_id INT IDENTITY(1,1) PRIMARY KEY,
  customer_name NVARCHAR(100) NOT NULL,
  signup_date DATE DEFAULT (GETDATE())
);
