class EmployeeSkill:

    def __init__(self, employee_skill_id, employee_id, skill_id, current_level):
        self.__employee_skill_id = employee_skill_id
        self.__employee_id = employee_id
        self.__skill_id = skill_id
        self.__current_level = current_level

    # Getters
    def get_employee_skill_id(self):
        return self.__employee_skill_id

    def get_employee_id(self):
        return self.__employee_id

    def get_skill_id(self):
        return self.__skill_id

    def get_current_level(self):
        return self.__current_level

    # Setters
    def set_employee_skill_id(self, value):
        self.__employee_skill_id = value

    def set_employee_id(self, value):
        self.__employee_id = value

    def set_skill_id(self, value):
        self.__skill_id = value

    def set_current_level(self, value):
        self.__current_level = value