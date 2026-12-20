USE SkillGapUpskillingDB;
GO

-- =====================================
-- 1. INSERT ROLES
-- =====================================

INSERT INTO Role (RoleName, Description)
VALUES
('Backend Developer', 'Develops server-side applications'),
('Frontend Developer', 'Develops user interfaces'),
('Data Analyst', 'Analyses and interprets data'),
('Data Scientist', 'Builds predictive models'),
('Software Tester', 'Performs software testing');
GO

-- =====================================
-- 2. INSERT SKILLS
-- =====================================

INSERT INTO Skill (SkillName, Description)
VALUES
('Python', 'Python programming'),
('Java', 'Java programming'),
('SQL', 'Database querying'),
('React', 'Frontend development'),
('Machine Learning', 'ML algorithms'),
('Communication', 'Communication skills'),
('Testing', 'Software testing'),
('Spring Boot', 'Java backend framework');
GO

-- =====================================
-- 3. INSERT EMPLOYEES
-- =====================================

INSERT INTO Employee
(EmployeeName, Email, RoleID, JoiningDate)
VALUES
('Arun Kumar', 'arun@gmail.com',
 (SELECT RoleID FROM Role WHERE RoleName = 'Backend Developer'), '2024-01-15'),

('Priya Sharma', 'priya@gmail.com',
 (SELECT RoleID FROM Role WHERE RoleName = 'Frontend Developer'), '2023-06-10'),

('Rahul Raj', 'rahul@gmail.com',
 (SELECT RoleID FROM Role WHERE RoleName = 'Data Analyst'), '2024-03-20'),

('Sneha Devi', 'sneha@gmail.com',
 (SELECT RoleID FROM Role WHERE RoleName = 'Data Scientist'), '2022-11-05'),

('Vikram Singh', 'vikram@gmail.com',
 (SELECT RoleID FROM Role WHERE RoleName = 'Software Tester'), '2023-08-12');
GO

-- ==========================================
-- 4. ROLE SKILL REQUIREMENTS
-- ==========================================

INSERT INTO RoleSkillRequirement
(RoleID, SkillID, RequiredLevel)
VALUES
(1, 2, 5), (1, 3, 4), (1, 8, 4),
(2, 4, 5), (2, 3, 3), (2, 6, 4),
(3, 3, 5), (3, 1, 3), (3, 6, 4),
(4, 1, 5), (4, 5, 5), (4, 3, 4),
(5, 7, 5), (5, 3, 3), (5, 6, 3);
GO

-- ==========================================
-- 5. EMPLOYEE SKILLS
-- ==========================================

INSERT INTO EmployeeSkill
(EmployeeID, SkillID, CurrentLevel)
VALUES
(1, 2, 3), (1, 3, 2), (1, 8, 2),
(2, 4, 3), (2, 3, 2), (2, 6, 3),
(3, 3, 3), (3, 1, 2), (3, 6, 3),
(4, 1, 3), (4, 5, 2), (4, 3, 3),
(5, 7, 3), (5, 3, 2), (5, 6, 3);
GO

-- ==========================================
-- 6. COURSES
-- ==========================================

INSERT INTO Course
(CourseName, Description, Capacity)
VALUES
('Advanced Java Programming', 'Advanced Java concepts', 2),
('SQL Masterclass', 'Advanced SQL and database management', 3),
('React Development', 'Frontend development using React', 2),
('Python for Data Science', 'Python and data analysis', 3),
('Machine Learning Fundamentals', 'Introduction to ML algorithms', 2);
GO

-- ==========================================
-- 7. COURSE SKILLS
-- ==========================================

INSERT INTO CourseSkill
(CourseID, SkillID)
VALUES
(1, 2), (1, 8),
(2, 3),
(3, 4), (3, 6),
(4, 1), (4, 3),
(5, 5), (5, 1), (5, 3);
GO

-- ==========================================
-- 8. ENROLMENTS
-- ==========================================

INSERT INTO Enrolment
(EmployeeID, CourseID, EnrolmentDate, Status)
VALUES
(1, 1, '2026-12-01', 'COMPLETED'),
(2, 1, '2026-12-02', 'ENROLLED'),
(3, 1, '2026-12-03', 'WAITLISTED'),

(1, 2, '2026-12-04', 'COMPLETED'),
(2, 2, '2026-12-05', 'ENROLLED'),
(3, 2, '2026-12-06', 'ENROLLED'),

(2, 3, '2026-12-07', 'COMPLETED'),
(4, 3, '2026-12-08', 'ENROLLED'),

(3, 4, '2026-12-09', 'COMPLETED'),
(4, 4, '2026-12-10', 'ENROLLED'),
(5, 4, '2026-12-11', 'WAITLISTED'),

(4, 5, '2026-12-12', 'COMPLETED'),
(5, 5, '2026-12-13', 'ENROLLED'),
(1, 5, '2026-12-14', 'WAITLISTED'),
(2, 5, '2026-12-15', 'ENROLLED');
GO

-- ==========================================
-- 9. VERIFY ALL TABLE RECORD COUNTS
-- ==========================================

SELECT 'Role' AS TableName, COUNT(*) AS TotalRecords FROM Role
UNION ALL
SELECT 'Employee', COUNT(*) FROM Employee
UNION ALL
SELECT 'Skill', COUNT(*) FROM Skill
UNION ALL
SELECT 'RoleSkillRequirement', COUNT(*) FROM RoleSkillRequirement
UNION ALL
SELECT 'EmployeeSkill', COUNT(*) FROM EmployeeSkill
UNION ALL
SELECT 'Course', COUNT(*) FROM Course
UNION ALL
SELECT 'CourseSkill', COUNT(*) FROM CourseSkill
UNION ALL
SELECT 'Enrolment', COUNT(*) FROM Enrolment;
GO