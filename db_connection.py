from pymongo import MongoClient

connection = MongoClient(
    host='localhost',
    port=27017
)

db = connection['unit8200_db']

collection = db['intel_data']

