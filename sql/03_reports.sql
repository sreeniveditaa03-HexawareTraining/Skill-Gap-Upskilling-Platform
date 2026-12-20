USE SkillGapUpskillingDB;
GO

-- ==========================================
-- R1: SKILL GAP PER EMPLOYEE
-- ==========================================

SELECT
    E.EmployeeID,
    E.EmployeeName,
    R.RoleName,
    S.SkillName,
    RSR.RequiredLevel,
    ISNULL(ES.CurrentLevel, 0) AS CurrentLevel,
    CASE
        WHEN ES.CurrentLevel IS NULL THEN RSR.RequiredLevel
        WHEN RSR.RequiredLevel > ES.CurrentLevel
        THEN RSR.RequiredLevel - ES.CurrentLevel
        ELSE 0
    END AS SkillGap
FROM Employee E
INNER JOIN Role R
    ON E.RoleID = R.RoleID
INNER JOIN RoleSkillRequirement RSR
    ON R.RoleID = RSR.RoleID
INNER JOIN Skill S
    ON RSR.SkillID = S.SkillID
LEFT JOIN EmployeeSkill ES
    ON E.EmployeeID = ES.EmployeeID
    AND RSR.SkillID = ES.SkillID
ORDER BY E.EmployeeID, S.SkillName;
GO


-- ==========================================
-- R2: COMPLETION RATE PER COURSE
-- ==========================================

SELECT
    C.CourseID,
    C.CourseName,
    COUNT(CASE
        WHEN E.Status IN ('ENROLLED', 'COMPLETED')
        THEN 1
    END) AS TotalParticipants,

    COUNT(CASE
        WHEN E.Status = 'COMPLETED'
        THEN 1
    END) AS CompletedParticipants,

    CAST(
        COUNT(CASE
            WHEN E.Status = 'COMPLETED'
            THEN 1
        END) * 100.0 /
        NULLIF(
            COUNT(CASE
                WHEN E.Status IN ('ENROLLED', 'COMPLETED')
                THEN 1
            END), 0
        )
    AS DECIMAL(5,2)) AS CompletionRate
FROM Course C
LEFT JOIN Enrolment E
    ON C.CourseID = E.CourseID
GROUP BY C.CourseID, C.CourseName
ORDER BY CompletionRate DESC;
GO


-- ==========================================
-- R3: MOST REQUIRED SKILLS ACROSS ROLES
-- ==========================================

SELECT
    S.SkillID,
    S.SkillName,
    COUNT(RSR.RoleID) AS NumberOfRoles,
    AVG(CAST(RSR.RequiredLevel AS DECIMAL(5,2)))
        AS AverageRequiredLevel
FROM Skill S
INNER JOIN RoleSkillRequirement RSR
    ON S.SkillID = RSR.SkillID
GROUP BY S.SkillID, S.SkillName
ORDER BY NumberOfRoles DESC, AverageRequiredLevel DESC;
GO


-- ==========================================
-- ADDITIONAL: EMPLOYEE SKILL GAP SUMMARY
-- ==========================================

SELECT
    E.EmployeeID,
    E.EmployeeName,
    R.RoleName,
    COUNT(RSR.SkillID) AS TotalRequiredSkills,

    SUM(
        CASE
            WHEN ES.CurrentLevel IS NULL
                 OR ES.CurrentLevel < RSR.RequiredLevel
            THEN 1
            ELSE 0
        END
    ) AS SkillsWithGaps,

    SUM(
        CASE
            WHEN ES.CurrentLevel IS NULL
            THEN RSR.RequiredLevel
            WHEN ES.CurrentLevel < RSR.RequiredLevel
            THEN RSR.RequiredLevel - ES.CurrentLevel
            ELSE 0
        END
    ) AS TotalSkillGap
FROM Employee E
INNER JOIN Role R
    ON E.RoleID = R.RoleID
INNER JOIN RoleSkillRequirement RSR
    ON R.RoleID = RSR.RoleID
LEFT JOIN EmployeeSkill ES
    ON E.EmployeeID = ES.EmployeeID
    AND RSR.SkillID = ES.SkillID
GROUP BY E.EmployeeID, E.EmployeeName, R.RoleName
ORDER BY TotalSkillGap DESC;
GO


USE SkillGapUpskillingDB;
GO

-- ==========================================
-- STEP 1: CREATE EMPLOYEE SKILL GAP VIEW
-- ==========================================

CREATE OR ALTER VIEW vw_EmployeeSkillGap
AS
SELECT
    E.EmployeeID,
    E.EmployeeName,
    R.RoleName,
    S.SkillName,
    RSR.RequiredLevel,
    ISNULL(ES.CurrentLevel, 0) AS CurrentLevel,

    CASE
        WHEN ES.CurrentLevel IS NULL
            THEN RSR.RequiredLevel
        WHEN ES.CurrentLevel < RSR.RequiredLevel
            THEN RSR.RequiredLevel - ES.CurrentLevel
        ELSE 0
    END AS SkillGap

FROM Employee E
INNER JOIN Role R
    ON E.RoleID = R.RoleID
INNER JOIN RoleSkillRequirement RSR
    ON R.RoleID = RSR.RoleID
INNER JOIN Skill S
    ON RSR.SkillID = S.SkillID
LEFT JOIN EmployeeSkill ES
    ON E.EmployeeID = ES.EmployeeID
    AND RSR.SkillID = ES.SkillID;
GO

-- ==========================================
-- STEP 2: DISPLAY VIEW
-- ==========================================

SELECT *
FROM vw_EmployeeSkillGap
ORDER BY EmployeeID, SkillName;
GO
