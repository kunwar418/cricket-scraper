import time
import sys
from scrappers.match_list import MatchListScraper
from scrappers.match_detail import MatchDetailScraper
from scrappers.live_score import LiveScoreScraper
from scrappers.scorecard import ScorecardScraper
from scrappers.db_handler import MongoDBHandler

class CricketScrapingSystem:
    def __init__(self):
        self.match_list_scraper = MatchListScraper()
        self.match_detail_scraper = MatchDetailScraper()
        self.live_scraper = LiveScoreScraper()
        self.scorecard_scraper = ScorecardScraper()
        self.db = MongoDBHandler()
    
    def scrape_all_matches(self):
        print("="*50)
        print("Fetching match list from CREX...")
        print("="*50)
        
        matches = self.match_list_scraper.get_match_ids()
        
        for match in matches:
            print(f"\nProcessing: {match['match_title']}")
            
            match_info = self.match_detail_scraper.scrape_match_info(
                match['match_url'], match['match_id']
            )
            self.db.save_match_info(match_info)
            print(f"  Saved match info for {match['match_title']}")
            
            squads = self.match_detail_scraper.scrape_squads(
                match['match_url'], match['match_id']
            )
            self.db.save_match_detail(squads)
            print(f"  Saved squads")
            
            time.sleep(2)
        
        print(f"\n Completed! Saved {len(matches)} matches to MongoDB")
        return matches
    
    def scrape_live_updates(self):
        print("\n" + "="*50)
        print("Checking for live updates...")
        print("="*50)
        
        matches = self.db.get_all_matches()
        
        for match in matches:
            match_url = match.get('match_url', '')
            match_id = match['match_id']
            
            live_data = self.live_scraper.scrape_live_score(match_url, match_id)
            
            if live_data.get('status') and live_data['status'] != "Not Started":
                self.db.save_live_score(live_data)
                print(f" Live: {match.get('match_title', match_id)} - {live_data['status']}")
                
                if live_data['status'] in ["Live", "Completed", "Result"]:
                    scorecard = self.scorecard_scraper.scrape_scorecard(match_url, match_id)
                    self.db.save_scorecard(scorecard)
                    print(f" Scorecard saved for {match.get('match_title', match_id)}")
            
            time.sleep(2)
    
    def run_once(self):
        self.scrape_all_matches()
        self.scrape_live_updates()
        print("\n" + "="*50)
        print("Scraping completed successfully!")
        print("="*50)

if __name__ == "__main__":
    system = CricketScrapingSystem()
    
    print("\n CRICKET SCRAPING SYSTEM")
    print("1. Run once (scrape all matches and live updates)")
    print("2. Scrape only match list")
    print("3. Scrape only live updates")
    
    choice = input("\nChoose option (1/2/3): ")
    
    if choice == "1":
        system.run_once()
    elif choice == "2":
        system.scrape_all_matches()
    elif choice == "3":
        system.scrape_live_updates()
    else:
        print("Invalid choice")