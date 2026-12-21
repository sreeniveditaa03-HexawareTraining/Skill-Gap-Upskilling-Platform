# Skill Gap and Upskilling Learning Platform

## 1. Project Overview

The **Skill Gap and Upskilling Learning Platform** is a console-based application developed using Python, Microsoft SQL Server, and MongoDB.

The application helps organizations identify employee skill gaps, manage role-based skill requirements, recommend relevant training courses, and track employee learning progress.

It maintains structured business data in SQL Server and records successful business operations in MongoDB for activity tracking and auditing.

## 2. Objectives

- Maintain employee, role, and skill information.
- Define the skills and proficiency levels required for different roles.
- Track employees' current skill levels.
- Identify skill gaps between employees' existing skills and target role requirements.
- Manage training courses and their associated skills.
- Enrol employees in courses while enforcing course capacity.
- Track course completion and update employee skill levels.
- Maintain an activity log of successful operations.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12.7 | Application development |
| Microsoft SQL Server | Relational database |
| MongoDB | Activity logging |
| PyODBC | Python–SQL Server connectivity |
| PyMongo | Python–MongoDB connectivity |
| Pytest | Unit testing |
| VS Code | Development environment |
| Git and GitHub | Version control |

**Note:** The project was developed and tested using Python 3.12.7.

## 4. Key Features

### 4.1 Master Data Management
- Add and manage roles.
- Add and manage skills.
- Register employees.
- Define role-based skill requirements.
- Update employee skill levels.

### 4.2 Skill Gap Analysis
- Compare employee skill levels with target role requirements.
- Identify missing skills.
- Calculate the difference between current and required proficiency levels.

### 4.3 Course Management
- Add training courses.
- Map courses to relevant skills.
- Define course seat capacity.
- Enrol employees in training courses.
- Prevent duplicate enrolments.
- Place employees on a waitlist when a course is full.

### 4.4 Course Completion
- Record course completion.
- Update employee skill levels after successful completion.
- Maintain course enrolment status.

### 4.5 Reports

The application provides the following reports:

| Report | Description |
|---|---|
| R1 – Employee Skill Gap Report | Displays skill gaps for employees based on role requirements. |
| R2 – Course Completion Report | Displays course enrolment and completion statistics. |
| R3 – Most Required Skills Report | Identifies skills most frequently required across roles. |

### 4.6 MongoDB Activity Logging

Successful business operations are recorded in MongoDB.

Each activity log contains:
- Operation name
- Related record ID
- User who performed the operation
- Timestamp
- Details stored in a subdocument

The application supports:
- Searching activity logs using a record ID.
- Searching activity logs within a date range.
- Viewing operation counts grouped by operation type.

## 5. Business Rules

The application enforces the following business rules:

1. If a course reaches its maximum capacity, additional enrolments are placed on the waitlist.
2. An employee cannot enrol in the same course more than once.
3. Employee skill levels increase only after completing a related course.
4. Skill levels must remain between 1 and 5.
5. Course capacity must be greater than zero.

## Sprint Planning and Implementation

The Skill Gap and Upskilling Learning Platform was developed incrementally across three sprints. Each sprint focused on specific modules and deliverables to ensure systematic development and testing.

### Sprint 1 – Database Design and Project Setup (Days 1–3)

**Objective:** Establish the database structure and initial project architecture.

**Activities:**
- Analysed the case study and identified functional requirements.
- Identified the main entities and their relationships.
- Designed the Entity Relationship (ER) diagram.
- Created the SQL Server database `SkillGapUpskillingDB`.
- Created the eight relational database tables with primary keys, foreign keys, unique constraints, and validation checks.
- Inserted sample records into the database.
- Created Python project folders and entity classes.

**Deliverables:**
- ER diagram.
- SQL database schema and sample data.
- Python project structure.
- Entity classes for all major database entities.

### Sprint 2 – Core Business Logic and Database Integration (Days 4–7)

**Objective:** Implement the application's core functionality and integrate SQL Server with MongoDB.

**Activities:**
- Implemented database connection utilities using PyODBC.
- Configured MongoDB connectivity using PyMongo.
- Created the property reader to load database configuration from the settings file.
- Implemented the service interface and service implementation.
- Developed functionality to:
  - Add and manage roles, skills, and employees.
  - Define skill requirements for roles.
  - Maintain employee skill levels.
  - Add courses and map courses to skills.
  - Calculate employee skill gaps.
  - Enrol employees in courses.
  - Record course completion and update employee skill levels.
- Implemented business rules for duplicate enrolments, course capacity, waitlisting, and skill-level validation.
- Implemented MongoDB activity logging for successful business operations.
- Created custom exception classes.

**Deliverables:**
- SQL Server and MongoDB integration.
- DAO and service implementation.
- Core business functionalities (FR1–FR5).
- Business rule validation and exception handling.
- MongoDB activity logging.

### Sprint 3 – Application Integration, Testing and Documentation (Days 8–10)

**Objective:** Integrate all modules into a complete application, validate functionality, and prepare project documentation.

**Activities:**
- Developed the menu-driven console application in `main_module.py`.
- Integrated entity, DAO, service, utility, and exception modules.
- Implemented report generation:
  - Employee Skill Gap Report.
  - Course Completion Rate Report.
  - Most Required Skills Across Roles Report.
- Implemented MongoDB activity log search by record ID and date range.
- Implemented activity counts grouped by operation type.
- Created and executed unit tests using PyTest.
- Verified database operations and MongoDB activity logs.
- Tested business rules, validation, and exception handling.
- Prepared the project README and final presentation.

**Deliverables:**
- Fully integrated menu-driven Python application.
- Three SQL-based reports and a database view.
- MongoDB activity log search and aggregation.
- Unit testing results: **21 tests passed, 0 failed**.
- Project documentation and presentation.

### Sprint Summary

| Sprint | Focus Area | Key Outcome |
|---|---|---|
| Sprint 1 | Database Design and Project Setup | Database schema, ER diagram, sample data, and entity classes |
| Sprint 2 | Core Development and Integration | Business logic, SQL Server and MongoDB connectivity, and validation |
| Sprint 3 | Application Integration and Testing | Console application, reports, unit tests, and documentation |

The three-sprint approach helped develop the platform in a structured manner, progressing from database design to business logic implementation and finally to application integration, testing, and documentation.

## 6. Project Structure

```text
Skill-Gap-Upskilling-Platform/
│
├── config/
│   └── db.properties
│
├── dao/
│   ├── __init__.py
│   ├── mongo_activity_log.py
│   ├── service_implementation.py
│   └── service_interface.py
│
├── entity/
│   ├── __init__.py
│   ├── course.py
│   ├── course_skill.py
│   ├── employee.py
│   ├── employee_skill.py
│   ├── enrollment.py
│   ├── role.py
│   ├── role_skill.py
│   └── skill.py
│
├── exception/
│   ├── __init__.py
│   └── custom_exceptions.py
│
├── main/
│   ├── __init__.py
│   └── main_module.py
│
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_insert_sample_data.sql
│   ├── 03_reports.sql
│   └── 04_transactions.sql
│
├── tests/
│   ├── __init__.py
│   └── test_service.py
│
├── util/
│   ├── __init__.py
│   ├── db_connection.py
│   ├── mongo_connection.py
│   └── property_reader.py
│
├── requirements.txt
└── README.md
```

## 7. Database Design

The project uses two databases for different purposes.

### 7.1 Microsoft SQL Server

Database name: `SkillGapUpskillingDB`

The relational database contains eight main tables:

1. Role
2. Employee
3. Skill
4. RoleSkillRequirement
5. EmployeeSkill
6. Course
7. CourseSkill
8. Enrolment

The database uses:
- Primary keys
- Foreign keys
- Unique constraints
- NOT NULL constraints
- CHECK constraints
- A normalized relational structure (3NF)

An SQL view, `vw_EmployeeSkillGap`, is also provided to support skill gap reporting.

### 7.2 MongoDB

Database name: `SkillGapActivityDB`

Collection name: `activity_logs`

MongoDB stores activity records separately from the relational business data.

## 8. Installation and Setup

### Prerequisites

Install the following:

- Python 3.12.7
- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- MongoDB Community Server
- MongoDB Compass
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/sreeniveditaa03-HexawareTraining/Skill-Gap-Upskilling-Platform.git
```

Navigate into the project directory:

```bash
cd Skill-Gap-Upskilling-Platform
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure SQL Server

Open SQL Server Management Studio and connect to your SQL Server instance.

Execute the SQL scripts in the following order:

1. `sql/01_create_tables.sql`
2. `sql/02_insert_sample_data.sql`
3. `sql/03_reports.sql`
4. `sql/04_transactions.sql`

These scripts create the database structure, insert sample records, define reports and demonstrate SQL transactions.

**Note:** The transaction script demonstrates COMMIT and ROLLBACK operations. Execute it according to the instructions in the script, since it modifies and rolls back sample data.

### Step 5: Configure MongoDB

Start MongoDB Community Server.

Open MongoDB Compass and connect using:

```text
mongodb://localhost:27017/
```

Create the following database and collection if they do not already exist:

```text
Database: SkillGapActivityDB
Collection: activity_logs
```

### Step 6: Configure Database Properties

Update `config/db.properties` with your local database configuration:

```properties
SQL_SERVER=.\SQLEXPRESS
SQL_DATABASE=SkillGapUpskillingDB
SQL_DRIVER=ODBC Driver 18 for SQL Server
SQL_TRUSTED_CONNECTION=yes
SQL_TRUST_SERVER_CERTIFICATE=yes

MONGO_URI=mongodb://localhost:27017/
MONGO_DATABASE=SkillGapActivityDB
```

Update the SQL Server instance, database name, and driver if your local configuration differs.

Database connection details are maintained in the properties file instead of being hard-coded in the application.

## 9. Running the Application

Make sure that:
- The virtual environment is activated.
- SQL Server is running.
- MongoDB is running.
- The database configuration is correct.

From the project root directory, execute:

```bash
python -m main.main_module
```

The application displays a menu-driven console interface.

Follow the menu instructions to perform operations such as adding employees, managing skills, enrolling employees in courses, generating reports, and viewing activity logs.

## 10. Unit Testing

The project uses Pytest for unit testing.

The test file is:

```text
tests/test_service.py
```

Run the test suite using:

```bash
python -m pytest tests/test_service.py -v
```

### Test Results

**Total test cases: 21**

**Passed: 21**

**Failed: 0**

The test suite covers:

- Role and skill creation
- Employee creation
- Role skill requirement management
- Employee skill updates
- Skill-level validation
- Course creation and skill mapping
- Skill gap calculation
- Successful course enrolment
- Waitlist handling
- Duplicate enrolment prevention
- Course completion
- Error handling
- Employee and course retrieval

## 11. Application Architecture

The project follows a layered architecture.

| Layer | Responsibility |
|---|---|
| Entity | Represents application domain objects. |
| DAO | Contains service logic and database activity logging. |
| Util | Handles database connections and configuration reading. |
| Exception | Defines custom application exceptions. |
| Main | Provides the menu-driven application interface. |
| Tests | Contains automated unit tests. |

This separation improves maintainability, readability, and testability.

## 12. Transaction Management

SQL transactions are used to maintain data consistency during operations involving multiple database changes.

The project demonstrates:
- COMMIT for successfully completed transactions.
- ROLLBACK when an operation fails.
- Transactional updates during course completion and employee skill progression.

## 13. Future Enhancements

Potential future improvements include:

- Automatic promotion of waitlisted employees when seats become available.
- Course recommendation based on individual employee skill gaps.
- A graphical user interface.
- Web-based access for employees and administrators.
- Advanced learning analytics and dashboards.
- Role-based authentication and authorization.

## 14. Conclusion

The Skill Gap and Upskilling Learning Platform provides a structured solution for identifying employee skill gaps and managing organizational training activities.

By combining Python, SQL Server, and MongoDB, the project demonstrates object-oriented programming, relational database management, NoSQL activity logging, transaction handling, exception management, and automated testing.
