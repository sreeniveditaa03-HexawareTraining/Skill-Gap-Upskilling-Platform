class ValidationException(Exception):
    """Raised when input validation fails."""
    pass


class NotFoundException(Exception):
    """Raised when a requested record does not exist."""
    pass


class DuplicateEnrollmentException(Exception):
    """Raised when an employee tries to enrol twice."""
    pass


class InvalidSkillLevelException(Exception):
    """Raised when a skill level is outside the allowed range."""
    pass


class CourseNotFoundException(Exception):
    """Raised when the requested course does not exist."""
    pass


class EmployeeNotFoundException(Exception):
    """Raised when the requested employee does not exist."""
    pass