from pymongo import MongoClient

from util.property_reader import PropertyReader


class MongoConnection:

    _client = None

    @classmethod
    def get_database(cls):

        if cls._client is None:
            mongo_uri = PropertyReader.get_property("MONGO_URI")
            cls._client = MongoClient(mongo_uri)

        database_name = PropertyReader.get_property(
            "MONGO_DATABASE"
        )

        return cls._client[database_name]

    @classmethod
    def close_connection(cls):

        if cls._client is not None:
            cls._client.close()
            cls._client = None