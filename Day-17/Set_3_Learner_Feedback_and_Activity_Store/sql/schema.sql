
IF DB_ID('LearnerDB') IS NULL
    CREATE DATABASE LearnerDB;
GO

USE LearnerDB;
GO

IF OBJECT_ID('dbo.Enrollments', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Enrollments (
        EnrollmentID INT IDENTITY(1,1) PRIMARY KEY,
        LearnerID INT NOT NULL,
        CourseName VARCHAR(150) NOT NULL,
        EnrollmentDate DATE NOT NULL DEFAULT CAST(GETDATE() AS DATE),
        CompletionPercentage DECIMAL(5,2) NOT NULL DEFAULT 0,

        CONSTRAINT CK_Enrollment_Progress
            CHECK (
                CompletionPercentage >= 0
                AND CompletionPercentage <= 100
            )
    );
END;
GO

IF OBJECT_ID('dbo.Learners', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Learners (
        LearnerID INT PRIMARY KEY,
        LearnerName VARCHAR(100) NOT NULL,
        Email VARCHAR(150) NOT NULL UNIQUE
    );
END;
GO

IF NOT EXISTS (SELECT 1 FROM dbo.Learners)
BEGIN
    INSERT INTO dbo.Learners (LearnerID, LearnerName, Email)
    VALUES
        (1, 'Arun', 'arun@example.com'),
        (2, 'Bala', 'bala@example.com'),
        (3, 'Charan', 'charan@example.com');
END;
GO

IF NOT EXISTS (SELECT 1 FROM dbo.Enrollments)
BEGIN
    INSERT INTO dbo.Enrollments
        (LearnerID, CourseName, CompletionPercentage)
    VALUES
        (1, 'Python Programming', 75),
        (1, 'SQL Fundamentals', 90),
        (2, 'Python Programming', 45),
        (3, 'MongoDB Basics', 80);
END;
GO
