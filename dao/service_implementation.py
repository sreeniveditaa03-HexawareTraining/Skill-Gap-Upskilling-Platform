from dao.service_interface import ServiceInterface
from util.db_connection import DBConnection
from dao.mongo_activity_log import MongoActivityLog
from exception.custom_exceptions import (
ValidationException,
NotFoundException,
DuplicateEnrollmentException,
InvalidSkillLevelException
)

class ServiceImplementation(ServiceInterface):

    # --------------------------------------------------
    # ROLE MANAGEMENT
    # --------------------------------------------------

    def add_role(self, role_name, description):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Role (RoleName, Description)
                OUTPUT INSERTED.RoleID
                VALUES (?, ?)
                """,
                (role_name, description)
            )

            role_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ADD_ROLE",
                role_id,
                "ADMIN",
                {"role_name": role_name}
            )

            return role_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # SKILL MANAGEMENT
    # --------------------------------------------------

    def add_skill(self, skill_name, description):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Skill (SkillName, Description)
                OUTPUT INSERTED.SkillID
                VALUES (?, ?)
                """,
                (skill_name, description)
            )

            skill_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ADD_SKILL",
                skill_id,
                "ADMIN",
                {"skill_name": skill_name}
            )

            return skill_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # EMPLOYEE MANAGEMENT
    # --------------------------------------------------

    def add_employee(self, employee_name, email, role_id):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Employee
                (EmployeeName, Email, RoleID, JoiningDate)
                OUTPUT INSERTED.EmployeeID
                VALUES (?, ?, ?, GETDATE())
                """,
                (employee_name, email, role_id)
            )

            employee_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ADD_EMPLOYEE",
                employee_id,
                "ADMIN",
                {
                    "employee_name": employee_name,
                    "email": email,
                    "role_id": role_id
                }
            )

            return employee_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # ROLE SKILL REQUIREMENTS
    # --------------------------------------------------

    def add_role_skill_requirement(
        self, role_id, skill_id, required_level
    ):

        if not 1 <= required_level <= 5:
            raise InvalidSkillLevelException(
                "Required skill level must be between 1 and 5."
            )

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO RoleSkillRequirement
                (RoleID, SkillID, RequiredLevel)
                OUTPUT INSERTED.RequirementID
                VALUES (?, ?, ?)
                """,
                (role_id, skill_id, required_level)
            )

            requirement_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ADD_ROLE_SKILL_REQUIREMENT",
                requirement_id,
                "ADMIN",
                {
                    "role_id": role_id,
                    "skill_id": skill_id,
                    "required_level": required_level
                }
            )

            return requirement_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # EMPLOYEE SKILL MANAGEMENT
    # --------------------------------------------------

    def update_employee_skill(
        self, employee_id, skill_id, current_level
    ):

        if not 1 <= current_level <= 5:
            raise InvalidSkillLevelException(
                "Skill level must be between 1 and 5."
            )

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT EmployeeSkillID
                FROM EmployeeSkill
                WHERE EmployeeID = ? AND SkillID = ?
                """,
                (employee_id, skill_id)
            )

            existing = cursor.fetchone()

            if existing:
                cursor.execute(
                    """
                    UPDATE EmployeeSkill
                    SET CurrentLevel = ?
                    WHERE EmployeeID = ? AND SkillID = ?
                    """,
                    (current_level, employee_id, skill_id)
                )
            else:
                cursor.execute(
                    """
                    INSERT INTO EmployeeSkill
                    (EmployeeID, SkillID, CurrentLevel)
                    VALUES (?, ?, ?)
                    """,
                    (employee_id, skill_id, current_level)
                )

            connection.commit()

            MongoActivityLog.log_activity(
                "UPDATE_EMPLOYEE_SKILL",
                employee_id,
                "ADMIN",
                {
                    "skill_id": skill_id,
                    "current_level": current_level
                }
            )

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # COURSE MANAGEMENT
    # --------------------------------------------------

    def add_course(self, course_name, description, capacity):

        if capacity <= 0:
            raise ValidationException(
                "Course capacity must be greater than zero."
            )

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO Course
                (CourseName, Description, Capacity)
                OUTPUT INSERTED.CourseID
                VALUES (?, ?, ?)
                """,
                (course_name, description, capacity)
            )

            course_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ADD_COURSE",
                course_id,
                "ADMIN",
                {"course_name": course_name, "capacity": capacity}
            )

            return course_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # COURSE SKILL MAPPING
    # --------------------------------------------------

    def map_course_skill(self, course_id, skill_id):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO CourseSkill (CourseID, SkillID)
                OUTPUT INSERTED.CourseSkillID
                VALUES (?, ?)
                """,
                (course_id, skill_id)
            )

            mapping_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "MAP_COURSE_SKILL",
                mapping_id,
                "ADMIN",
                {
                    "course_id": course_id,
                    "skill_id": skill_id
                }
            )

            return mapping_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # SKILL GAP ANALYSIS
    # --------------------------------------------------

    def calculate_skill_gap(self, employee_id, target_role_id):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    S.SkillID,
                    S.SkillName,
                    RSR.RequiredLevel,
                    ISNULL(ES.CurrentLevel, 0) AS CurrentLevel,
                    CASE
                        WHEN RSR.RequiredLevel >
                            ISNULL(ES.CurrentLevel, 0)
                        THEN RSR.RequiredLevel -
                            ISNULL(ES.CurrentLevel, 0)
                        ELSE 0
                    END AS SkillGap
                FROM RoleSkillRequirement RSR
                INNER JOIN Skill S
                    ON RSR.SkillID = S.SkillID
                LEFT JOIN EmployeeSkill ES
                    ON ES.SkillID = S.SkillID
                    AND ES.EmployeeID = ?
                WHERE RSR.RoleID = ?
                ORDER BY SkillGap DESC
                """,
                (employee_id, target_role_id)
            )

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()

    # --------------------------------------------------
    # COURSE ENROLMENT
    # --------------------------------------------------

    def enroll_employee(
        self, employee_id, course_id, performed_by
    ):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT CourseID, Capacity
                FROM Course WITH (UPDLOCK, HOLDLOCK)
                WHERE CourseID = ?
                """,
                (course_id,)
            )

            course = cursor.fetchone()

            if not course:
                raise NotFoundException("Course not found.")

            cursor.execute(
                """
                SELECT EnrolmentID
                FROM Enrolment
                WHERE EmployeeID = ? AND CourseID = ?
                """,
                (employee_id, course_id)
            )

            if cursor.fetchone():
                raise DuplicateEnrollmentException(
                    "Employee has already enrolled in this course."
                )

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM Enrolment
                WHERE CourseID = ? AND Status = 'ENROLLED'
                """,
                (course_id,)
            )

            enrolled_count = cursor.fetchone()[0]

            status = (
                "ENROLLED"
                if enrolled_count < course.Capacity
                else "WAITLISTED"
            )

            cursor.execute(
                """
                INSERT INTO Enrolment
                (EmployeeID, CourseID, EnrolmentDate, Status)
                OUTPUT INSERTED.EnrolmentID
                VALUES (?, ?, GETDATE(), ?)
                """,
                (employee_id, course_id, status)
            )

            enrolment_id = cursor.fetchone()[0]
            connection.commit()

            MongoActivityLog.log_activity(
                "ENROLL_EMPLOYEE",
                enrolment_id,
                performed_by,
                {
                    "employee_id": employee_id,
                    "course_id": course_id,
                    "status": status
                }
            )

            return {
                "enrolment_id": enrolment_id,
                "status": status
            }

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # COURSE COMPLETION AND SKILL UPDATING
    # --------------------------------------------------

    def complete_course(self, enrolment_id, performed_by):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT EmployeeID, CourseID, Status
                FROM Enrolment WITH (UPDLOCK, HOLDLOCK)
                WHERE EnrolmentID = ?
                """,
                (enrolment_id,)
            )

            enrolment = cursor.fetchone()

            if not enrolment:
                raise NotFoundException("Enrolment not found.")

            employee_id = enrolment.EmployeeID
            course_id = enrolment.CourseID

            if enrolment.Status != "ENROLLED":
                raise ValidationException(
                    "Only enrolled employees can complete a course."
                )

            cursor.execute(
                """
                UPDATE Enrolment
                SET Status = 'COMPLETED'
                WHERE EnrolmentID = ?
                """,
                (enrolment_id,)
            )

            cursor.execute(
                """
                SELECT SkillID
                FROM CourseSkill
                WHERE CourseID = ?
                """,
                (course_id,)
            )

            skills = cursor.fetchall()

            for skill in skills:

                skill_id = skill.SkillID

                cursor.execute(
                    """
                    SELECT EmployeeSkillID, CurrentLevel
                    FROM EmployeeSkill
                    WHERE EmployeeID = ? AND SkillID = ?
                    """,
                    (employee_id, skill_id)
                )

                existing = cursor.fetchone()

                if existing:
                    new_level = min(existing.CurrentLevel + 1, 5)

                    cursor.execute(
                        """
                        UPDATE EmployeeSkill
                        SET CurrentLevel = ?
                        WHERE EmployeeSkillID = ?
                        """,
                        (new_level, existing.EmployeeSkillID)
                    )

                else:
                    cursor.execute(
                        """
                        INSERT INTO EmployeeSkill
                        (EmployeeID, SkillID, CurrentLevel)
                        VALUES (?, ?, 1)
                        """,
                        (employee_id, skill_id)
                    )

            connection.commit()

            MongoActivityLog.log_activity(
                "COMPLETE_COURSE",
                enrolment_id,
                performed_by,
                {
                    "employee_id": employee_id,
                    "course_id": course_id,
                    "skills_updated": [
                        skill.SkillID for skill in skills
                    ]
                }
            )

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    # --------------------------------------------------
    # REPORT 1: EMPLOYEE SKILL GAP
    # --------------------------------------------------

    def get_employee_skill_gap_report(self):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT *
                FROM vw_EmployeeSkillGap
                ORDER BY EmployeeID, SkillName
                """
            )

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()

    # --------------------------------------------------
    # REPORT 2: COURSE COMPLETION RATE
    # --------------------------------------------------

    def get_course_completion_report(self):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    C.CourseID,
                    C.CourseName,
                    COUNT(E.EnrolmentID) AS TotalEnrolments,
                    SUM(
                        CASE WHEN E.Status = 'COMPLETED'
                        THEN 1 ELSE 0 END
                    ) AS Completed,
                    CAST(
                        100.0 * SUM(
                            CASE WHEN E.Status = 'COMPLETED'
                            THEN 1 ELSE 0 END
                        ) /
                        NULLIF(
                            SUM(
                                CASE WHEN E.Status IN
                                ('ENROLLED', 'COMPLETED')
                                THEN 1 ELSE 0 END
                            ), 0
                        )
                        AS DECIMAL(5,2)
                    ) AS CompletionRate
                FROM Course C
                LEFT JOIN Enrolment E
                    ON C.CourseID = E.CourseID
                GROUP BY C.CourseID, C.CourseName
                ORDER BY C.CourseID
                """
            )

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()

    # --------------------------------------------------
    # REPORT 3: MOST REQUIRED SKILLS
    # --------------------------------------------------

    def get_most_required_skills_report(self):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT
                    S.SkillID,
                    S.SkillName,
                    COUNT(RSR.RoleID) AS RequiredByRoles,
                    AVG(CAST(RSR.RequiredLevel AS FLOAT))
                        AS AverageRequiredLevel
                FROM Skill S
                INNER JOIN RoleSkillRequirement RSR
                    ON S.SkillID = RSR.SkillID
                GROUP BY S.SkillID, S.SkillName
                ORDER BY RequiredByRoles DESC
                """
            )

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()

    # --------------------------------------------------
    # LIST ALL EMPLOYEES
    # --------------------------------------------------

    def get_all_employees(self):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    E.EmployeeID,
                    E.EmployeeName,
                    E.Email,
                    R.RoleName,
                    E.JoiningDate
                FROM Employee E
                INNER JOIN Role R ON E.RoleID = R.RoleID
                ORDER BY E.EmployeeID
            """)

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()

    # --------------------------------------------------
    # LIST ALL COURSES
    # --------------------------------------------------

    def get_all_courses(self):

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    C.CourseID,
                    C.CourseName,
                    C.Description,
                    C.Capacity,
                    COUNT(
                        CASE WHEN E.Status = 'ENROLLED'
                        THEN 1 END
                    ) AS EnrolledCount
                FROM Course C
                LEFT JOIN Enrolment E
                    ON C.CourseID = E.CourseID
                GROUP BY
                    C.CourseID,
                    C.CourseName,
                    C.Description,
                    C.Capacity
                ORDER BY C.CourseID
            """)

            columns = [column[0] for column in cursor.description]

            return [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

        finally:
            connection.close()