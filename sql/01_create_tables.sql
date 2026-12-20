USE SkillGapUpskillingDB;
GO

-- 1. ROLE TABLE
CREATE TABLE Role (
    RoleID INT IDENTITY(1,1) PRIMARY KEY,
    RoleName VARCHAR(100) NOT NULL UNIQUE,
    Description VARCHAR(255)
);
GO

-- 2. EMPLOYEE TABLE
CREATE TABLE Employee (
    EmployeeID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeName VARCHAR(100) NOT NULL,
    Email VARCHAR(150) NOT NULL UNIQUE,
    RoleID INT NOT NULL,
    JoiningDate DATE,
    CONSTRAINT FK_Employee_Role
        FOREIGN KEY (RoleID) REFERENCES Role(RoleID)
);
GO

-- 3. SKILL TABLE
CREATE TABLE Skill (
    SkillID INT IDENTITY(1,1) PRIMARY KEY,
    SkillName VARCHAR(100) NOT NULL UNIQUE,
    Description VARCHAR(255)
);
GO

-- 4. ROLE SKILL REQUIREMENT TABLE
CREATE TABLE RoleSkillRequirement (
    RequirementID INT IDENTITY(1,1) PRIMARY KEY,
    RoleID INT NOT NULL,
    SkillID INT NOT NULL,
    RequiredLevel INT NOT NULL,
    CONSTRAINT FK_RoleSkill_Role
        FOREIGN KEY (RoleID) REFERENCES Role(RoleID),
    CONSTRAINT FK_RoleSkill_Skill
        FOREIGN KEY (SkillID) REFERENCES Skill(SkillID),
    CONSTRAINT UQ_RoleSkill UNIQUE (RoleID, SkillID),
    CONSTRAINT CK_RequiredLevel
        CHECK (RequiredLevel BETWEEN 1 AND 5)
);
GO

-- 5. EMPLOYEE SKILL TABLE
CREATE TABLE EmployeeSkill (
    EmployeeSkillID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT NOT NULL,
    SkillID INT NOT NULL,
    CurrentLevel INT NOT NULL,
    CONSTRAINT FK_EmployeeSkill_Employee
        FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID),
    CONSTRAINT FK_EmployeeSkill_Skill
        FOREIGN KEY (SkillID) REFERENCES Skill(SkillID),
    CONSTRAINT UQ_EmployeeSkill UNIQUE (EmployeeID, SkillID),
    CONSTRAINT CK_CurrentLevel
        CHECK (CurrentLevel BETWEEN 1 AND 5)
);
GO

-- 6. COURSE TABLE
CREATE TABLE Course (
    CourseID INT IDENTITY(1,1) PRIMARY KEY,
    CourseName VARCHAR(150) NOT NULL,
    Description VARCHAR(255),
    Capacity INT NOT NULL,
    CONSTRAINT CK_CourseCapacity CHECK (Capacity > 0)
);
GO

-- 7. COURSE SKILL TABLE
CREATE TABLE CourseSkill (
    CourseSkillID INT IDENTITY(1,1) PRIMARY KEY,
    CourseID INT NOT NULL,
    SkillID INT NOT NULL,
    CONSTRAINT FK_CourseSkill_Course
        FOREIGN KEY (CourseID) REFERENCES Course(CourseID),
    CONSTRAINT FK_CourseSkill_Skill
        FOREIGN KEY (SkillID) REFERENCES Skill(SkillID),
    CONSTRAINT UQ_CourseSkill UNIQUE (CourseID, SkillID)
);
GO

-- 8. ENROLMENT TABLE
CREATE TABLE Enrolment (
    EnrolmentID INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeID INT NOT NULL,
    CourseID INT NOT NULL,
    EnrolmentDate DATE NOT NULL DEFAULT GETDATE(),
    Status VARCHAR(20) NOT NULL,
    CONSTRAINT FK_Enrolment_Employee
        FOREIGN KEY (EmployeeID) REFERENCES Employee(EmployeeID),
    CONSTRAINT FK_Enrolment_Course
        FOREIGN KEY (CourseID) REFERENCES Course(CourseID),
    CONSTRAINT UQ_Enrolment UNIQUE (EmployeeID, CourseID),
    CONSTRAINT CK_EnrolmentStatus
        CHECK (Status IN ('ENROLLED', 'WAITLISTED', 'COMPLETED', 'CANCELLED'))
);
GO
