class Course:

    def __init__(self, course_id, course_name, description, capacity):
        self.__course_id = course_id
        self.__course_name = course_name
        self.__description = description
        self.__capacity = capacity

    # Getters
    def get_course_id(self):
        return self.__course_id

    def get_course_name(self):
        return self.__course_name

    def get_description(self):
        return self.__description

    def get_capacity(self):
        return self.__capacity

    # Setters
    def set_course_id(self, value):
        self.__course_id = value

    def set_course_name(self, value):
        self.__course_name = value

    def set_description(self, value):
        self.__description = value

    def set_capacity(self, value):
        self.__capacity = value