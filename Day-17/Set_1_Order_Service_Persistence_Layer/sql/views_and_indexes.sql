
USE OrderServiceDB;
GO

CREATE OR ALTER VIEW dbo.vw_order_summary
AS
SELECT
    o.OrderID,
    o.CustomerName,
    p.ProductName,
    o.Quantity,
    o.TotalAmount,
    o.OrderStatus,
    o.OrderDate
FROM dbo.Orders o
INNER JOIN dbo.Products p
    ON o.ProductID = p.ProductID;
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.indexes
    WHERE name = 'IX_Orders_CustomerName'
      AND object_id = OBJECT_ID('dbo.Orders')
)
BEGIN
    CREATE INDEX IX_Orders_CustomerName
    ON dbo.Orders(CustomerName);
END;
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.indexes
    WHERE name = 'IX_Orders_OrderDate'
      AND object_id = OBJECT_ID('dbo.Orders')
)
BEGIN
    CREATE INDEX IX_Orders_OrderDate
    ON dbo.Orders(OrderDate);
END;
GO
