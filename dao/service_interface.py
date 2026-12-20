from abc import ABC, abstractmethod

class ServiceInterface(ABC):

    @abstractmethod
    def add_role(self, role_name, description):
        pass

    @abstractmethod
    def add_skill(self, skill_name, description):
        pass

    @abstractmethod
    def add_employee(self, employee_name, email, role_id):
        pass

    @abstractmethod
    def add_role_skill_requirement(
        self, role_id, skill_id, required_level
    ):
        pass

    @abstractmethod
    def update_employee_skill(
        self, employee_id, skill_id, current_level
    ):
        pass

    @abstractmethod
    def add_course(self, course_name, description, capacity):
        pass

    @abstractmethod
    def map_course_skill(self, course_id, skill_id):
        pass

    @abstractmethod
    def calculate_skill_gap(self, employee_id, target_role_id):
        pass

    @abstractmethod
    def enroll_employee(self, employee_id, course_id, performed_by):
        pass

    @abstractmethod
    def complete_course(self, enrolment_id, performed_by):
        pass

    @abstractmethod
    def get_all_employees(self):
        pass

    @abstractmethod
    def get_all_courses(self):
        pass