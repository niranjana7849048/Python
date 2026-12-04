
USE OrderServiceDB;
GO

CREATE OR ALTER PROCEDURE dbo.usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @UnitPrice DECIMAL(10,2);
    DECLARE @OrderID INT;

    IF @Quantity <= 0
        THROW 50001, 'Quantity must be greater than zero.', 1;

    BEGIN TRY
        BEGIN TRANSACTION;

        SELECT @UnitPrice = UnitPrice
        FROM dbo.Products WITH (UPDLOCK, HOLDLOCK)
        WHERE ProductID = @ProductID
          AND StockQuantity >= @Quantity;

        IF @UnitPrice IS NULL
            THROW 50002, 'Product not found or insufficient stock.', 1;

        UPDATE dbo.Products
        SET StockQuantity = StockQuantity - @Quantity
        WHERE ProductID = @ProductID
          AND StockQuantity >= @Quantity;

        IF @@ROWCOUNT = 0
            THROW 50002, 'Insufficient stock.', 1;

        INSERT INTO dbo.Orders (
            CustomerName,
            ProductID,
            Quantity,
            TotalAmount
        )
        VALUES (
            @CustomerName,
            @ProductID,
            @Quantity,
            @UnitPrice * @Quantity
        );

        SET @OrderID = SCOPE_IDENTITY();

        COMMIT TRANSACTION;

        SELECT
            @OrderID AS OrderID,
            @UnitPrice * @Quantity AS TotalAmount;

    END TRY
    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        THROW;

    END CATCH
END;
GO
