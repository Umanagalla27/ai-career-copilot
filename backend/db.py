from pymongo import MongoClient 
from config import MONGO_URI 

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000) 
db = client["ai_career"] 

users = db["users"] 
history = db["history"] 
