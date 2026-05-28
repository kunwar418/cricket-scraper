import requests
from bs4 import BeautifulSoup
import time

class LiveScoreScraper:
    def __init__(self):
        self.base_url = "https://crex.com"
    
    def scrape_live_score(self, match_url, match_id):
        live_url = match_url.replace('/match/', '/match/live/')
        try:
            response = requests.get(live_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            soup = BeautifulSoup(response.text, 'html.parser')
            
            live_data = {
                'match_id': match_id,
                'status': self._extract_status(soup),
                'current_score': self._extract_score(soup),
                'current_over': self._extract_over(soup),
                'batting_team': self._extract_batting_team(soup),
                'bowling_team': self._extract_bowling_team(soup),
                'current_run_rate': self._extract_run_rate(soup),
                'last_wicket': self._extract_last_wicket(soup),
                'timestamp': time.time()
            }
            return live_data
        except Exception as e:
            print(f"Error scraping live score: {e}")
            return {'match_id': match_id, 'status': 'Not Started', 'error': str(e)}
    
    def _extract_status(self, soup):
        status_elem = soup.select_one('.match-status, .live-status, [class*="status"]')
        return status_elem.text.strip() if status_elem else "Not Started"
    
    def _extract_score(self, soup):
        score_elem = soup.select_one('.current-score, .inning-score, [class*="score"]')
        return score_elem.text.strip() if score_elem else "0/0"
    
    def _extract_over(self, soup):
        over_elem = soup.select_one('.current-over, .over-number, [class*="over"]')
        return over_elem.text.strip() if over_elem else "0.0"
    
    def _extract_batting_team(self, soup):
        team_elem = soup.select_one('.batting-team, .team-batting, [class*="batting"]')
        return team_elem.text.strip() if team_elem else "Unknown"
    
    def _extract_bowling_team(self, soup):
        team_elem = soup.select_one('.bowling-team, .team-bowling, [class*="bowling"]')
        return team_elem.text.strip() if team_elem else "Unknown"
    
    def _extract_run_rate(self, soup):
        rr_elem = soup.select_one('.run-rate, .current-rr, [class*="run-rate"]')
        return rr_elem.text.strip() if rr_elem else "0.00"
    
    def _extract_last_wicket(self, soup):
        wicket_elem = soup.select_one('.last-wicket, .recent-wicket, [class*="wicket"]')
        return wicket_elem.text.strip() if wicket_elem else ""