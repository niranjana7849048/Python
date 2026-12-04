
USE LearnerDB;
GO

CREATE OR ALTER VIEW dbo.vw_learner_progress
AS
SELECT
    l.LearnerID,
    l.LearnerName,
    l.Email,
    e.EnrollmentID,
    e.CourseName,
    e.EnrollmentDate,
    e.CompletionPercentage
FROM dbo.Learners l
LEFT JOIN dbo.Enrollments e
    ON l.LearnerID = e.LearnerID;
GO

IF NOT EXISTS (
    SELECT 1
    FROM sys.indexes
    WHERE name = 'IX_Enrollments_LearnerID'
      AND object_id = OBJECT_ID('dbo.Enrollments')
)
BEGIN
    CREATE INDEX IX_Enrollments_LearnerID
    ON dbo.Enrollments(LearnerID);
END;
GO
