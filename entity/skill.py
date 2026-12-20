class Skill:

    def __init__(self, skill_id, skill_name, description):
        self.__skill_id = skill_id
        self.__skill_name = skill_name
        self.__description = description

    # Getters
    def get_skill_id(self):
        return self.__skill_id

    def get_skill_name(self):
        return self.__skill_name

    def get_description(self):
        return self.__description

    # Setters
    def set_skill_id(self, value):
        self.__skill_id = value

    def set_skill_name(self, value):
        self.__skill_name = value

    def set_description(self, value):
        self.__description = value