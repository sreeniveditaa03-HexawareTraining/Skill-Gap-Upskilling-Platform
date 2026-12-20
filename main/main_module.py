from datetime import datetime, timezone

from dao.service_implementation import ServiceImplementation
from dao.mongo_activity_log import MongoActivityLog
from util.mongo_connection import MongoConnection

from exception.custom_exceptions import (
    ValidationException,
    NotFoundException,
    DuplicateEnrollmentException,
    InvalidSkillLevelException
)


class MainModule:

    def __init__(self):
        self.service = ServiceImplementation()

    # --------------------------------------------------
    # INPUT HELPERS
    # --------------------------------------------------

    @staticmethod
    def get_integer(message):

        while True:
            try:
                return int(input(message))

            except ValueError:
                print("Please enter a valid integer.")

    @staticmethod
    def get_text(message):

        while True:
            value = input(message).strip()

            if value:
                return value

            print("Input cannot be empty.")

    @staticmethod
    def display_records(records):

        if not records:
            print("\nNo records found.")
            return

        for record in records:

            print("\n" + "-" * 55)

            for key, value in record.items():
                print(f"{key}: {value}")

        print("-" * 55)

    # --------------------------------------------------
    # ROLE MANAGEMENT
    # --------------------------------------------------

    def add_role(self):

        name = self.get_text("Enter role name: ")
        description = input("Enter description: ")

        role_id = self.service.add_role(name, description)

        print(f"\nRole added successfully. Role ID: {role_id}")

    # --------------------------------------------------
    # SKILL MANAGEMENT
    # --------------------------------------------------

    def add_skill(self):

        name = self.get_text("Enter skill name: ")
        description = input("Enter description: ")

        skill_id = self.service.add_skill(name, description)

        print(f"\nSkill added successfully. Skill ID: {skill_id}")

    # --------------------------------------------------
    # EMPLOYEE MANAGEMENT
    # --------------------------------------------------

    def add_employee(self):

        name = self.get_text("Enter employee name: ")
        email = self.get_text("Enter email: ")
        role_id = self.get_integer("Enter role ID: ")

        employee_id = self.service.add_employee(
            name,
            email,
            role_id
        )

        print(
            f"\nEmployee added successfully. "
            f"Employee ID: {employee_id}"
        )

    # --------------------------------------------------
    # ROLE SKILL REQUIREMENT
    # --------------------------------------------------

    def add_role_skill_requirement(self):

        role_id = self.get_integer("Enter role ID: ")
        skill_id = self.get_integer("Enter skill ID: ")
        level = self.get_integer(
            "Enter required skill level (1-5): "
        )

        requirement_id = self.service.add_role_skill_requirement(
            role_id,
            skill_id,
            level
        )

        print(
            f"\nRequirement added successfully. "
            f"Requirement ID: {requirement_id}"
        )

    # --------------------------------------------------
    # EMPLOYEE SKILL MANAGEMENT
    # --------------------------------------------------

    def update_employee_skill(self):

        employee_id = self.get_integer("Enter employee ID: ")
        skill_id = self.get_integer("Enter skill ID: ")
        level = self.get_integer(
            "Enter current skill level (1-5): "
        )

        self.service.update_employee_skill(
            employee_id,
            skill_id,
            level
        )

        print("\nEmployee skill updated successfully.")

    # --------------------------------------------------
    # COURSE MANAGEMENT
    # --------------------------------------------------

    def add_course(self):

        name = self.get_text("Enter course name: ")
        description = input("Enter course description: ")
        capacity = self.get_integer("Enter course capacity: ")

        course_id = self.service.add_course(
            name,
            description,
            capacity
        )

        print(f"\nCourse added successfully. Course ID: {course_id}")

    # --------------------------------------------------
    # COURSE SKILL MAPPING
    # --------------------------------------------------

    def map_course_skill(self):

        course_id = self.get_integer("Enter course ID: ")
        skill_id = self.get_integer("Enter skill ID: ")

        mapping_id = self.service.map_course_skill(
            course_id,
            skill_id
        )

        print(
            f"\nCourse skill mapping created. "
            f"Mapping ID: {mapping_id}"
        )

    # --------------------------------------------------
    # SKILL GAP ANALYSIS
    # --------------------------------------------------

    def calculate_skill_gap(self):

        employee_id = self.get_integer("Enter employee ID: ")
        role_id = self.get_integer("Enter target role ID: ")

        result = self.service.calculate_skill_gap(
            employee_id,
            role_id
        )

        print("\nEMPLOYEE SKILL GAP ANALYSIS")
        self.display_records(result)

    # --------------------------------------------------
    # COURSE ENROLMENT
    # --------------------------------------------------

    def enroll_employee(self):

        employee_id = self.get_integer("Enter employee ID: ")
        course_id = self.get_integer("Enter course ID: ")
        performed_by = self.get_text("Enter your name: ")

        result = self.service.enroll_employee(
            employee_id,
            course_id,
            performed_by
        )

        print("\nEnrolment processed successfully.")
        print(f"Enrolment ID: {result['enrolment_id']}")
        print(f"Status: {result['status']}")

        if result["status"] == "WAITLISTED":
            print("The course is full. Employee added to waitlist.")

    # --------------------------------------------------
    # COURSE COMPLETION
    # --------------------------------------------------

    def complete_course(self):

        enrolment_id = self.get_integer("Enter enrolment ID: ")
        performed_by = self.get_text("Enter your name: ")

        self.service.complete_course(
            enrolment_id,
            performed_by
        )

        print(
            "\nCourse completed successfully. "
            "Employee skill levels have been updated."
        )

    # --------------------------------------------------
    # REPORTS
    # --------------------------------------------------

    def employee_skill_gap_report(self):

        records = self.service.get_employee_skill_gap_report()

        print("\nEMPLOYEE SKILL GAP REPORT")
        self.display_records(records)

    def course_completion_report(self):

        records = self.service.get_course_completion_report()

        print("\nCOURSE COMPLETION REPORT")
        self.display_records(records)

    def most_required_skills_report(self):

        records = self.service.get_most_required_skills_report()

        print("\nMOST REQUIRED SKILLS REPORT")
        self.display_records(records)

    # --------------------------------------------------
    # VIEW ALL EMPLOYEES
    # --------------------------------------------------

    def view_employees(self):

        records = self.service.get_all_employees()

        print("\nEMPLOYEE LIST")
        self.display_records(records)

    # --------------------------------------------------
    # VIEW ALL COURSES
    # --------------------------------------------------

    def view_courses(self):

        records = self.service.get_all_courses()

        print("\nCOURSE LIST")
        self.display_records(records)

    # --------------------------------------------------
    # MONGODB ACTIVITY LOG SEARCH BY RECORD ID
    # --------------------------------------------------

    def search_activity_logs(self):

        record_id = self.get_integer(
            "Enter related record ID: "
        )

        records = MongoActivityLog.find_by_record_id(record_id)

        print("\nACTIVITY LOG SEARCH RESULTS")
        self.display_records(records)

    # --------------------------------------------------
    # MONGODB ACTIVITY LOG SEARCH BY DATE
    # --------------------------------------------------

    def search_activity_logs_by_date(self):

        try:
            start_input = self.get_text(
                "Enter start date (YYYY-MM-DD): "
            )

            end_input = self.get_text(
                "Enter end date (YYYY-MM-DD): "
            )

            start_date = datetime.strptime(
                start_input,
                "%Y-%m-%d"
            ).replace(tzinfo=timezone.utc)

            end_date = datetime.strptime(
                end_input,
                "%Y-%m-%d"
            ).replace(
                hour=23,
                minute=59,
                second=59,
                microsecond=999999,
                tzinfo=timezone.utc
            )

        except ValueError:
            raise ValidationException(
                "Invalid date. Please use YYYY-MM-DD format."
            )

        if start_date > end_date:
            raise ValidationException(
                "Start date cannot be after end date."
            )

        records = MongoActivityLog.find_by_date_range(
            start_date,
            end_date
        )

        print("\nACTIVITY LOGS WITHIN DATE RANGE")
        self.display_records(records)

    # --------------------------------------------------
    # MONGODB ACTIVITY COUNTS
    # --------------------------------------------------

    def display_activity_counts(self):

        counts = MongoActivityLog.get_operation_counts()

        print("\nACTIVITY COUNTS BY OPERATION")

        if not counts:
            print("No activity records available.")
            return

        for item in counts:

            print(
                f"{item['_id']}: "
                f"{item['total_operations']}"
            )

    # --------------------------------------------------
    # MAIN MENU
    # --------------------------------------------------

    def display_menu(self):

        print("\n" + "=" * 60)
        print("       SKILL GAP AND UPSKILLING LEARNING PLATFORM")
        print("=" * 60)

        print("""
EMPLOYEE AND SKILL MANAGEMENT

1.  Add Employee
2.  Add Role
3.  Add Skill
4.  Add Role Skill Requirement
5.  Update Employee Skill

COURSE MANAGEMENT

6.  Add Course
7.  Map Course to Skill
8.  Calculate Employee Skill Gap
9.  Enrol Employee in Course
10. Complete Course

REPORTS

11. Employee Skill Gap Report
12. Course Completion Report
13. Most Required Skills Report

MONGODB ACTIVITY LOGS

14. Search Activity Logs by Record ID
15. View Activity Counts
16. Search Activity Logs by Date Range

ADDITIONAL OPTIONS

17. View All Employees
18. View All Courses

0. Exit
""")

    # --------------------------------------------------
    # APPLICATION EXECUTION
    # --------------------------------------------------

    def run(self):

        menu_operations = {

            1: self.add_employee,
            2: self.add_role,
            3: self.add_skill,
            4: self.add_role_skill_requirement,
            5: self.update_employee_skill,

            6: self.add_course,
            7: self.map_course_skill,
            8: self.calculate_skill_gap,
            9: self.enroll_employee,
            10: self.complete_course,

            11: self.employee_skill_gap_report,
            12: self.course_completion_report,
            13: self.most_required_skills_report,

            14: self.search_activity_logs,
            15: self.display_activity_counts,
            16: self.search_activity_logs_by_date,

            17: self.view_employees,
            18: self.view_courses
        }

        try:

            while True:

                self.display_menu()

                choice = self.get_integer(
                    "Enter your choice: "
                )

                if choice == 0:

                    print(
                        "\nThank you for using "
                        "Skill Gap and Upskilling Learning Platform!"
                    )

                    break

                operation = menu_operations.get(choice)

                if operation is None:

                    print(
                        "\nInvalid choice. "
                        "Please select a valid menu option."
                    )

                    continue

                try:

                    operation()

                except (
                    ValidationException,
                    NotFoundException,
                    DuplicateEnrollmentException,
                    InvalidSkillLevelException
                ) as error:

                    print(f"\nBusiness Error: {error}")

                except Exception as error:

                    print(f"\nOperation failed: {error}")

        finally:

            MongoConnection.close_connection()


# --------------------------------------------------
# APPLICATION ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    application = MainModule()
    application.run()