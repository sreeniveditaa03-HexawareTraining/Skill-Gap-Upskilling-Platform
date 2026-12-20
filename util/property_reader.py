import os


class PropertyReader:

    _config = {}

    @classmethod
    def load_properties(cls):
        project_root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        config_path = os.path.join(
            project_root,
            "config",
            "db.properties"
        )

        if not os.path.exists(config_path):
            raise FileNotFoundError(
                "Database configuration file not found."
            )

        cls._config = {}

        with open(config_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    cls._config[key.strip()] = value.strip()

        return cls._config

    @classmethod
    def get_property(cls, key):
        if not cls._config:
            cls.load_properties()

        if key not in cls._config:
            raise KeyError(f"Configuration key '{key}' not found.")

        return cls._config[key]