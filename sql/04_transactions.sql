USE SkillGapUpskillingDB;
GO

-- ==========================================
-- TRANSACTION 1: COMMIT
-- Employee 2 completes SQL Masterclass
-- ==========================================

BEGIN TRY

    BEGIN TRANSACTION;

    -- Step 1: Update enrolment status

    UPDATE Enrolment
    SET Status = 'COMPLETED'
    WHERE EmployeeID = 2
      AND CourseID = 2
      AND Status = 'ENROLLED';

    IF @@ROWCOUNT <> 1
        THROW 50001, 'Eligible enrolment not found.', 1;

    -- Step 2: Increase employee SQL skill level

    UPDATE ES
    SET CurrentLevel =
        CASE
            WHEN CurrentLevel < 5
            THEN CurrentLevel + 1
            ELSE 5
        END
    FROM EmployeeSkill ES
    INNER JOIN CourseSkill CS
        ON ES.SkillID = CS.SkillID
    WHERE ES.EmployeeID = 2
      AND CS.CourseID = 2;

    IF @@ROWCOUNT = 0
        THROW 50002, 'Employee skill record not found.', 1;

    COMMIT TRANSACTION;

    PRINT 'Transaction committed successfully.';

END TRY

BEGIN CATCH

    IF @@TRANCOUNT > 0
        ROLLBACK TRANSACTION;

    PRINT ERROR_MESSAGE();

END CATCH;
GO


-- ==========================================
-- TRANSACTION 2: ROLLBACK DEMONSTRATION
-- ==========================================

BEGIN TRANSACTION;

UPDATE EmployeeSkill
SET CurrentLevel = 5
WHERE EmployeeID = 2
  AND SkillID = 3;

PRINT 'Temporary skill update performed.';

ROLLBACK TRANSACTION;

PRINT 'Transaction rolled back successfully.';
GO


-- ==========================================
-- VERIFY FINAL DATA
-- ==========================================

SELECT
    E.EmployeeName,
    C.CourseName,
    EN.Status
FROM Enrolment EN
INNER JOIN Employee E
    ON EN.EmployeeID = E.EmployeeID
INNER JOIN Course C
    ON EN.CourseID = C.CourseID
WHERE EN.EmployeeID = 2
  AND EN.CourseID = 2;

SELECT
    E.EmployeeName,
    S.SkillName,
    ES.CurrentLevel
FROM EmployeeSkill ES
INNER JOIN Employee E
    ON ES.EmployeeID = E.EmployeeID
INNER JOIN Skill S
    ON ES.SkillID = S.SkillID
WHERE ES.EmployeeID = 2
  AND ES.SkillID = 3;
GO