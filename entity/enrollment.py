class Enrolment:

    def __init__(self, enrolment_id, employee_id, course_id,
                 enrolment_date, status):

        self.__enrolment_id = enrolment_id
        self.__employee_id = employee_id
        self.__course_id = course_id
        self.__enrolment_date = enrolment_date
        self.__status = status

    # Getters
    def get_enrolment_id(self):
        return self.__enrolment_id

    def get_employee_id(self):
        return self.__employee_id

    def get_course_id(self):
        return self.__course_id

    def get_enrolment_date(self):
        return self.__enrolment_date

    def get_status(self):
        return self.__status

    # Setters
    def set_enrolment_id(self, value):
        self.__enrolment_id = value

    def set_employee_id(self, value):
        self.__employee_id = value

    def set_course_id(self, value):
        self.__course_id = value

    def set_enrolment_date(self, value):
        self.__enrolment_date = value

    def set_status(self, value):
        self.__status = value