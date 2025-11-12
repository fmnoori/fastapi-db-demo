from pymongo import MongoClient

# Connect to MongoDB (local database)
client = MongoClient("mongodb://localhost:27017/")

# Create or connect to database
db = client["user_database"]

# Create or connect to collection
user_collection = db["users"]
