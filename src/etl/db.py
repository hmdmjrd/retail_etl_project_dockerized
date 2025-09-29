import os
from pymongo import MongoClient

def get_mongo():
    host = os.getenv("MONGO_HOST", "mongo")  # پیش‌فرض: mongo
    port = int(os.getenv("MONGO_PORT", "27017"))
    dbname = os.getenv("MONGO_DB", "retail_db")

    client = MongoClient(host=host, port=port, serverSelectionTimeoutMS=20000)
    client.admin.command("ping")  # تست سریع
    return client[dbname]
