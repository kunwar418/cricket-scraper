from datetime import datetime
from typing import List, Optional

class MatchInfo:
    def __init__(self):
        self.match_id: str = None
        self.match_title: str = None
        self.series_name: str = None
        self.match_date: str = None
        self.match_time: str = None
        self.venue: str = None
        self.team1: str = None
        self.team2: str = None
        self.match_url: str = None
        self.scraped_at: float = None

class LiveScore:
    def __init__(self):
        self.match_id: str = None
        self.status: str = None
        self.current_score: str = None
        self.current_over: str = None
        self.batting_team: str = None
        self.bowling_team: str = None
        self.current_run_rate: str = None
        self.last_wicket: str = None
        self.timestamp: float = None

class Scorecard:
    def __init__(self):
        self.match_id: str = None
        self.team1_innings: dict = None
        self.team2_innings: dict = None
        self.batting_stats: list = None
        self.bowling_stats: list = None
        self.fall_of_wickets: list = None

class Squad:
    def __init__(self):
        self.match_id: str = None
        self.team1_squad: list = None
        self.team2_squad: list = None