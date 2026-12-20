import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import pytest
from unittest.mock import MagicMock, patch
from types import SimpleNamespace

from dao.service_implementation import ServiceImplementation
from util.db_connection import DBConnection
from dao.mongo_activity_log import MongoActivityLog

from exception.custom_exceptions import (
    ValidationException,
    NotFoundException,
    DuplicateEnrollmentException,
    InvalidSkillLevelException
)


@pytest.fixture
def service():
    return ServiceImplementation()


@pytest.fixture
def mock_database():
    connection = MagicMock()
    cursor = MagicMock()

    connection.cursor.return_value = cursor

    with patch.object(
        DBConnection,
        "get_connection",
        return_value=connection
    ):
        with patch.object(
            MongoActivityLog,
            "log_activity"
        ) as mock_log:

            yield connection, cursor, mock_log


# --------------------------------------------------
# ROLE MANAGEMENT TESTS
# --------------------------------------------------

def test_add_role_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (10,)

    result = service.add_role(
        "Cloud Engineer",
        "Cloud infrastructure management"
    )

    assert result == 10
    connection.commit.assert_called_once()
    log.assert_called_once()


def test_add_role_database_error(service, mock_database):
    connection, cursor, log = mock_database

    cursor.execute.side_effect = Exception("Database error")

    with pytest.raises(Exception):
        service.add_role("Developer", "Software development")

    connection.rollback.assert_called_once()


# --------------------------------------------------
# SKILL MANAGEMENT TESTS
# --------------------------------------------------

def test_add_skill_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (15,)

    result = service.add_skill(
        "Docker",
        "Containerization technology"
    )

    assert result == 15
    connection.commit.assert_called_once()
    log.assert_called_once()


# --------------------------------------------------
# EMPLOYEE MANAGEMENT TESTS
# --------------------------------------------------

def test_add_employee_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (20,)

    result = service.add_employee(
        "Arun Kumar",
        "arun@example.com",
        1
    )

    assert result == 20
    connection.commit.assert_called_once()
    log.assert_called_once()


# --------------------------------------------------
# ROLE SKILL REQUIREMENT TESTS
# --------------------------------------------------

def test_add_role_skill_requirement_success(
    service, mock_database
):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (5,)

    result = service.add_role_skill_requirement(
        1, 2, 4
    )

    assert result == 5
    connection.commit.assert_called_once()


def test_role_skill_requirement_invalid_level(service):
    with pytest.raises(InvalidSkillLevelException):
        service.add_role_skill_requirement(1, 2, 6)


# --------------------------------------------------
# EMPLOYEE SKILL TESTS
# --------------------------------------------------

def test_update_employee_skill_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (1,)

    service.update_employee_skill(1, 2, 4)

    connection.commit.assert_called_once()
    log.assert_called_once()


def test_update_employee_skill_invalid_level(service):
    with pytest.raises(InvalidSkillLevelException):
        service.update_employee_skill(1, 2, 0)


# --------------------------------------------------
# COURSE MANAGEMENT TESTS
# --------------------------------------------------

def test_add_course_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (6,)

    result = service.add_course(
        "Docker Fundamentals",
        "Learn Docker",
        20
    )

    assert result == 6
    connection.commit.assert_called_once()
    log.assert_called_once()


def test_add_course_invalid_capacity(service):
    with pytest.raises(ValidationException):
        service.add_course(
            "Docker Fundamentals",
            "Learn Docker",
            0
        )


# --------------------------------------------------
# COURSE SKILL MAPPING TEST
# --------------------------------------------------

def test_map_course_skill_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = (10,)

    result = service.map_course_skill(6, 9)

    assert result == 10
    connection.commit.assert_called_once()
    log.assert_called_once()


# --------------------------------------------------
# SKILL GAP ANALYSIS TEST
# --------------------------------------------------

def test_calculate_skill_gap(service, mock_database):
    connection, cursor, log = mock_database

    cursor.description = [
        ("SkillID",),
        ("SkillName",),
        ("RequiredLevel",),
        ("CurrentLevel",),
        ("SkillGap",)
    ]

    cursor.fetchall.return_value = [
        (9, "Docker", 4, 2, 2)
    ]

    result = service.calculate_skill_gap(1, 6)

    assert len(result) == 1
    assert result[0]["SkillName"] == "Docker"
    assert result[0]["SkillGap"] == 2


# --------------------------------------------------
# ENROLMENT TESTS
# --------------------------------------------------

def test_enroll_employee_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.side_effect = [
        SimpleNamespace(CourseID=6, Capacity=2),
        None,
        (1,),
        (19,)
    ]

    result = service.enroll_employee(1, 6, "ADMIN")

    assert result["enrolment_id"] == 19
    assert result["status"] == "ENROLLED"
    connection.commit.assert_called_once()
    log.assert_called_once()


def test_enroll_employee_waitlisted(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.side_effect = [
        SimpleNamespace(CourseID=6, Capacity=2),
        None,
        (2,),
        (20,)
    ]

    result = service.enroll_employee(3, 6, "ADMIN")

    assert result["status"] == "WAITLISTED"
    assert result["enrolment_id"] == 20


def test_enroll_employee_duplicate(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.side_effect = [
        SimpleNamespace(CourseID=6, Capacity=2),
        (10,)
    ]

    with pytest.raises(DuplicateEnrollmentException):
        service.enroll_employee(1, 6, "ADMIN")

    connection.rollback.assert_called_once()
    log.assert_not_called()


def test_enroll_employee_course_not_found(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = None

    with pytest.raises(NotFoundException):
        service.enroll_employee(1, 999, "ADMIN")

    connection.rollback.assert_called_once()


# --------------------------------------------------
# COURSE COMPLETION TESTS
# --------------------------------------------------

def test_complete_course_success(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.side_effect = [
        SimpleNamespace(
            EmployeeID=1,
            CourseID=6,
            Status="ENROLLED"
        ),
        None
    ]

    cursor.fetchall.return_value = [
        SimpleNamespace(SkillID=9)
    ]

    service.complete_course(16, "ADMIN")

    connection.commit.assert_called_once()
    log.assert_called_once()


def test_complete_course_not_found(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = None

    with pytest.raises(NotFoundException):
        service.complete_course(999, "ADMIN")

    connection.rollback.assert_called_once()


def test_complete_course_invalid_status(service, mock_database):
    connection, cursor, log = mock_database

    cursor.fetchone.return_value = SimpleNamespace(
        EmployeeID=1,
        CourseID=6,
        Status="WAITLISTED"
    )

    with pytest.raises(ValidationException):
        service.complete_course(18, "ADMIN")

    connection.rollback.assert_called_once()


# --------------------------------------------------
# EMPLOYEE AND COURSE LIST TESTS
# --------------------------------------------------

def test_get_all_employees(service, mock_database):
    connection, cursor, log = mock_database

    cursor.description = [
        ("EmployeeID",),
        ("EmployeeName",),
        ("Email",),
        ("RoleName",),
        ("JoiningDate",)
    ]

    cursor.fetchall.return_value = [
        (1, "Arun Kumar", "arun@example.com", "Developer", None)
    ]

    result = service.get_all_employees()

    assert len(result) == 1
    assert result[0]["EmployeeName"] == "Arun Kumar"


def test_get_all_courses(service, mock_database):
    connection, cursor, log = mock_database

    cursor.description = [
        ("CourseID",),
        ("CourseName",),
        ("Description",),
        ("Capacity",),
        ("EnrolledCount",)
    ]

    cursor.fetchall.return_value = [
        (6, "Docker Fundamentals", "Learn Docker", 20, 5)
    ]

    result = service.get_all_courses()

    assert len(result) == 1
    assert result[0]["CourseName"] == "Docker Fundamentals"
    assert result[0]["EnrolledCount"] == 5