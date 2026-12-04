
IF DB_ID('OrderServiceDB') IS NULL
    CREATE DATABASE OrderServiceDB;
GO

USE OrderServiceDB;
GO

IF OBJECT_ID('dbo.Products', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Products (
        ProductID INT IDENTITY(1,1) PRIMARY KEY,
        ProductName VARCHAR(100) NOT NULL,
        UnitPrice DECIMAL(10,2) NOT NULL,
        StockQuantity INT NOT NULL,

        CONSTRAINT CK_Products_Price
            CHECK (UnitPrice > 0),

        CONSTRAINT CK_Products_Stock
            CHECK (StockQuantity >= 0)
    );
END;
GO

IF OBJECT_ID('dbo.Orders', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Orders (
        OrderID INT IDENTITY(1,1) PRIMARY KEY,
        CustomerName VARCHAR(100) NOT NULL,
        ProductID INT NOT NULL,
        Quantity INT NOT NULL,
        TotalAmount DECIMAL(12,2) NOT NULL,
        OrderStatus VARCHAR(20) NOT NULL DEFAULT 'PLACED',
        OrderDate DATETIME2 NOT NULL DEFAULT SYSDATETIME(),

        CONSTRAINT FK_Orders_Products
            FOREIGN KEY (ProductID)
            REFERENCES dbo.Products(ProductID),

        CONSTRAINT CK_Orders_Quantity
            CHECK (Quantity > 0)
    );
END;
GO

IF NOT EXISTS (
    SELECT 1 FROM dbo.Products
)
BEGIN
    INSERT INTO dbo.Products
        (ProductName, UnitPrice, StockQuantity)
    VALUES
        ('Laptop', 55000.00, 1000),
        ('Keyboard', 1500.00, 500),
        ('Mouse', 750.00, 300);
END;
GO
