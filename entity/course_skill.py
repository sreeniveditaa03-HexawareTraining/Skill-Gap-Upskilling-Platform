class CourseSkill:

    def __init__(self, course_skill_id, course_id, skill_id):
        self.__course_skill_id = course_skill_id
        self.__course_id = course_id
        self.__skill_id = skill_id

    # Getters
    def get_course_skill_id(self):
        return self.__course_skill_id

    def get_course_id(self):
        return self.__course_id

    def get_skill_id(self):
        return self.__skill_id

    # Setters
    def set_course_skill_id(self, value):
        self.__course_skill_id = value

    def set_course_id(self, value):
        self.__course_id = value

    def set_skill_id(self, value):
        self.__skill_id = value