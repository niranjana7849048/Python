
USE LearnerDB;
GO

-- LearnerDAO uses parameterized SELECT queries.
-- No stored procedure is required for this assignment set.

SELECT
    LearnerID,
    LearnerName,
    Email
FROM dbo.Learners;
GO
