from pymongo import MongoClient
from datetime import datetime

class MongoDBHandler:
    def __init__(self, db_name="cricket_db"):
        self.client = MongoClient('mongodb://localhost:27017/')
        self.db = self.client[db_name]
        
        self.matches = self.db.matches
        self.squads = self.db.squads
        self.live_scores = self.db.live_scores
        self.scorecards = self.db.scorecards
    
    def save_match_info(self, match_data):
        match_data['saved_at'] = datetime.now()
        return self.matches.update_one(
            {'match_id': match_data['match_id']},
            {'$set': match_data},
            upsert=True
        )
    
    def save_match_detail(self, detail_data):
        detail_data['saved_at'] = datetime.now()
        return self.matches.update_one(
            {'match_id': detail_data['match_id']},
            {'$set': detail_data},
            upsert=True
        )
    
    def save_live_score(self, live_data):
        live_data['saved_at'] = datetime.now()
        return self.live_scores.update_one(
            {'match_id': live_data['match_id']},
            {'$set': live_data},
            upsert=True
        )
    
    def save_scorecard(self, scorecard_data):
        scorecard_data['saved_at'] = datetime.now()
        return self.scorecards.update_one(
            {'match_id': scorecard_data['match_id']},
            {'$set': scorecard_data},
            upsert=True
        )
    
    def get_all_matches(self):
        return list(self.matches.find())
    
    def get_match_by_id(self, match_id):
        return self.matches.find_one({'match_id': match_id})