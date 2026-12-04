
USE BankTransferDB;
GO

CREATE OR ALTER PROCEDURE dbo.usp_TransferMoney
    @FromAccountID INT,
    @ToAccountID INT,
    @Amount DECIMAL(12,2),
    @Status VARCHAR(30) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    SET @Status = 'FAILED';

    IF @Amount <= 0
    BEGIN
        SET @Status = 'INVALID_AMOUNT';
        RETURN;
    END;

    IF @FromAccountID = @ToAccountID
    BEGIN
        SET @Status = 'SAME_ACCOUNT';
        RETURN;
    END;

    BEGIN TRY
        BEGIN TRANSACTION;

        DECLARE @FromBalance DECIMAL(12,2);

        -- Lock both account rows in a consistent order.
        SELECT AccountID
        FROM dbo.BankAccounts WITH (UPDLOCK, HOLDLOCK)
        WHERE AccountID IN (@FromAccountID, @ToAccountID)
        ORDER BY AccountID;

        SELECT @FromBalance = Balance
        FROM dbo.BankAccounts
        WHERE AccountID = @FromAccountID;

        IF @FromBalance IS NULL
            THROW 51001, 'Source account not found.', 1;

        IF NOT EXISTS (
            SELECT 1
            FROM dbo.BankAccounts
            WHERE AccountID = @ToAccountID
        )
            THROW 51002, 'Destination account not found.', 1;

        IF @FromBalance < @Amount
            THROW 51003, 'Insufficient balance.', 1;

        UPDATE dbo.BankAccounts
        SET Balance = Balance - @Amount
        WHERE AccountID = @FromAccountID;

        UPDATE dbo.BankAccounts
        SET Balance = Balance + @Amount
        WHERE AccountID = @ToAccountID;

        INSERT INTO dbo.Transfers (
            FromAccountID,
            ToAccountID,
            Amount,
            TransferStatus
        )
        VALUES (
            @FromAccountID,
            @ToAccountID,
            @Amount,
            'SUCCESS'
        );

        COMMIT TRANSACTION;

        SET @Status = 'SUCCESS';

    END TRY
    BEGIN CATCH

        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @Status = 'FAILED';

        THROW;

    END CATCH
END;
GO
