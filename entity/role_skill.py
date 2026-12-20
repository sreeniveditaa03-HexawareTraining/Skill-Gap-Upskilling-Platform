class RoleSkillRequirement:

    def __init__(self, requirement_id, role_id, skill_id, required_level):
        self.__requirement_id = requirement_id
        self.__role_id = role_id
        self.__skill_id = skill_id
        self.__required_level = required_level

    # Getters
    def get_requirement_id(self):
        return self.__requirement_id

    def get_role_id(self):
        return self.__role_id

    def get_skill_id(self):
        return self.__skill_id

    def get_required_level(self):
        return self.__required_level

    # Setters
    def set_requirement_id(self, value):
        self.__requirement_id = value

    def set_role_id(self, value):
        self.__role_id = value

    def set_skill_id(self, value):
        self.__skill_id = value

    def set_required_level(self, value):
        self.__required_level = value