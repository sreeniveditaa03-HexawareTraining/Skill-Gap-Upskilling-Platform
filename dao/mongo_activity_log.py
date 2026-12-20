from datetime import datetime, timezone

from util.mongo_connection import MongoConnection


class MongoActivityLog:

    COLLECTION_NAME = "activity_logs"

    @staticmethod
    def get_collection():
        database = MongoConnection.get_database()
        return database[MongoActivityLog.COLLECTION_NAME]

    @staticmethod
    def log_activity(
        operation,
        related_record_id,
        performed_by,
        details
    ):

        activity = {
            "operation": operation,
            "related_record_id": related_record_id,
            "performed_by": performed_by,
            "timestamp": datetime.now(timezone.utc),
            "details": details
        }

        MongoActivityLog.get_collection().insert_one(activity)

    @staticmethod
    def find_by_record_id(record_id):

        return list(
            MongoActivityLog.get_collection().find(
                {"related_record_id": record_id},
                {"_id": 0}
            ).sort("timestamp", -1)
        )

    @staticmethod
    def find_by_date_range(start_date, end_date):

        return list(
            MongoActivityLog.get_collection().find(
                {
                    "timestamp": {
                        "$gte": start_date,
                        "$lte": end_date
                    }
                },
                {"_id": 0}
            ).sort("timestamp", -1)
        )

    @staticmethod
    def get_operation_counts():

        pipeline = [
            {
                "$group": {
                    "_id": "$operation",
                    "total_operations": {"$sum": 1}
                }
            },
            {
                "$sort": {"total_operations": -1}
            }
        ]

        return list(
            MongoActivityLog.get_collection().aggregate(pipeline)
        )