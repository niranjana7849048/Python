
USE BankTransferDB;
GO

CREATE OR ALTER VIEW dbo.vw_transfer_summary
AS
SELECT
    t.TransferID,
    t.FromAccountID,
    source.AccountHolder AS FromAccountHolder,
    t.ToAccountID,
    destination.AccountHolder AS ToAccountHolder,
    t.Amount,
    t.TransferStatus,
    t.TransferDate
FROM dbo.Transfers t
INNER JOIN dbo.BankAccounts source
    ON t.FromAccountID = source.AccountID
INNER JOIN dbo.BankAccounts destination
    ON t.ToAccountID = destination.AccountID;
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.indexes
    WHERE name = 'IX_Transfers_FromAccountID'
      AND object_id = OBJECT_ID('dbo.Transfers')
)
BEGIN
    CREATE INDEX IX_Transfers_FromAccountID
    ON dbo.Transfers(FromAccountID);
END;
GO
