from fastapi import FastAPI
from models import User
from database import user_collection

app = FastAPI()

# 1️⃣ Insert sample data when app starts
@app.on_event("startup")
def insert_sample_data():
    if user_collection.count_documents({}) == 0:
        users = [
            {"first_name": "Ali", "last_name": "Khan", "email": "ali@gmail.com", "age": 25},
            {"first_name": "Sara", "last_name": "Malik", "email": "sara@gmail.com", "age": 30},
            {"first_name": "Ahmed", "last_name": "Raza", "email": "ahmed@gmail.com", "age": 28},
            {"first_name": "Noor", "last_name": "Fatima", "email": "noor@gmail.com", "age": 22},
        ]
        user_collection.insert_many(users)

# 2️⃣ Fetch all records
@app.get("/users")
def get_all_users():
    users = list(user_collection.find({}, {"_id": 0}))
    return {"users": users}
