
IF DB_ID('BankTransferDB') IS NULL
    CREATE DATABASE BankTransferDB;
GO

USE BankTransferDB;
GO

IF OBJECT_ID('dbo.Transfers', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Transfers (
        TransferID INT IDENTITY(1,1) PRIMARY KEY,
        FromAccountID INT NOT NULL,
        ToAccountID INT NOT NULL,
        Amount DECIMAL(12,2) NOT NULL,
        TransferStatus VARCHAR(20) NOT NULL,
        TransferDate DATETIME2 NOT NULL DEFAULT SYSDATETIME(),

        CONSTRAINT CK_Transfers_Amount
            CHECK (Amount > 0)
    );
END;
GO

IF OBJECT_ID('dbo.BankAccounts', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.BankAccounts (
        AccountID INT PRIMARY KEY,
        AccountHolder VARCHAR(100) NOT NULL,
        Balance DECIMAL(12,2) NOT NULL,

        CONSTRAINT CK_BankAccounts_Balance
            CHECK (Balance >= 0)
    );
END;
GO

IF NOT EXISTS (SELECT 1 FROM dbo.BankAccounts)
BEGIN
    INSERT INTO dbo.BankAccounts
        (AccountID, AccountHolder, Balance)
    VALUES
        (101, 'Arun', 10000),
        (102, 'Bala', 5000),
        (103, 'Charan', 8000);
END;
GO
