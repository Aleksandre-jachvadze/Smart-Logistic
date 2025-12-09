from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

def save_route(path, distance, eta, fuel_cost):
    db.routes.insert_one({
        "path": path,
        "distance": distance,
        "eta": eta,
        "fuel_cost": fuel_cost
    })

def get_route_history():
    return list(db.routes.find({}, {"_id": 0}))
