class Role:

    def __init__(self, role_id, role_name, description):
        self.__role_id = role_id
        self.__role_name = role_name
        self.__description = description

    # Getters
    def get_role_id(self):
        return self.__role_id

    def get_role_name(self):
        return self.__role_name

    def get_description(self):
        return self.__description

    # Setters
    def set_role_id(self, value):
        self.__role_id = value

    def set_role_name(self, value):
        self.__role_name = value

    def set_description(self, value):
        self.__description = value