import pyodbc

from util.property_reader import PropertyReader


class DBConnection:

    @staticmethod
    def get_connection():

        server = PropertyReader.get_property("SQL_SERVER")
        database = PropertyReader.get_property("SQL_DATABASE")
        driver = PropertyReader.get_property("SQL_DRIVER")

        trusted = PropertyReader.get_property(
            "SQL_TRUSTED_CONNECTION"
        )

        trust_certificate = PropertyReader.get_property(
            "SQL_TRUST_SERVER_CERTIFICATE"
        )

        connection_string = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"Trusted_Connection={trusted};"
            f"TrustServerCertificate={trust_certificate};"
        )

        return pyodbc.connect(connection_string)