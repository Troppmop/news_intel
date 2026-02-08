from pymongo import MongoClient

class   Mongo_contion:

    def __init__(self):
    
        client = MongoClient('mongodb://localhost:27017/')
        db = client['mydb']
        self.collection = db['my_col']

        self.collection.aggregate([{
   '$project': {
      'date': {
         '$dateFromString': {
            'dateString': '$publishedAt',
            'timezone': 'America/New_York'
         }
      }
   }
}, {'$group': {'_id': 'source'}}])
  

# נתונים לדוגמה המדמים את הפלט של מפתח 1
sample_articles = [
    {
        "entity": "Hamas",
        "title": "New conflict reported in Gaza",
        "description": "The recent conflict has led to increased tensions in the region.",
        "source": "Al Jazeera",
        "publishedAt": "2026-02-07T10:00:00Z",
        "url": "https://example.com/1",
        "processed": False
    },
    {
        "entity": "Hezbollah",
        "title": "Tensions on the northern border",
        "description": "Reports of a potential threat and military build-up.",
        "source": "BBC News",
        "publishedAt": "2026-02-08T12:00:00Z",
        "url": "https://example.com/2",
        "processed": False
    },
    {
        "entity": "Iran",
        "title": "Diplomatic peace talks resume",
        "description": "A new agreement might lead to stabilization and peace.",
        "source": "Reuters",
        "publishedAt": "2026-02-06T09:00:00Z",
        "url": "https://example.com/3",
        "processed": False
    }
]