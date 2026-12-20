class Employee:

    def __init__(self, employee_id, employee_name, email, role_id, joining_date):
        self.__employee_id = employee_id
        self.__employee_name = employee_name
        self.__email = email
        self.__role_id = role_id
        self.__joining_date = joining_date

    # Getters
    def get_employee_id(self):
        return self.__employee_id

    def get_employee_name(self):
        return self.__employee_name

    def get_email(self):
        return self.__email

    def get_role_id(self):
        return self.__role_id

    def get_joining_date(self):
        return self.__joining_date

    # Setters
    def set_employee_id(self, value):
        self.__employee_id = value

    def set_employee_name(self, value):
        self.__employee_name = value

    def set_email(self, value):
        self.__email = value

    def set_role_id(self, value):
        self.__role_id = value

    def set_joining_date(self, value):
        self.__joining_date = value