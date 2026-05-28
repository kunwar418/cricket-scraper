from celery import Celery
import time

app = Celery('tasks', broker='redis://localhost:6379/0')

@app.task
def scrape_match_task(match_url, match_id):
    from scrappers.match_detail import MatchDetailScraper
    from scrappers.live_score import LiveScoreScraper
    from scrappers.scorecard import ScorecardScraper
    from scrappers.db_handler import MongoDBHandler
    
    db = MongoDBHandler()
    detail_scraper = MatchDetailScraper()
    live_scraper = LiveScoreScraper()
    scorecard_scraper = ScorecardScraper()
    
    match_info = detail_scraper.scrape_match_info(match_url, match_id)
    db.save_match_detail(match_info)
    
    return {'status': 'completed', 'match_id': match_id}

@app.task
def scrape_live_task(match_url, match_id):
    from scrappers.live_score import LiveScoreScraper
    from scrappers.db_handler import MongoDBHandler
    
    db = MongoDBHandler()
    live_scraper = LiveScoreScraper()
    
    live_data = live_scraper.scrape_live_score(match_url, match_id)
    db.save_live_score(live_data)
    
    return {'status': 'updated', 'match_id': match_id}