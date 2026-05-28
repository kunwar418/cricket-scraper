import requests
from bs4 import BeautifulSoup
import time

class MatchDetailScraper:
    def __init__(self):
        self.base_url = "https://crex.com"
    
    def scrape_match_info(self, match_url, match_id):
        try:
            response = requests.get(match_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            soup = BeautifulSoup(response.text, 'html.parser')
            
            match_info = {
                'match_id': match_id,
                'match_url': match_url,
                'match_title': self._extract_title(soup),
                'venue': self._extract_venue(soup),
                'match_date': self._extract_date(soup),
                'match_time': self._extract_time(soup),
                'series_name': self._extract_series(soup),
                'team1': self._extract_team1(soup),
                'team2': self._extract_team2(soup),
                'scraped_at': time.time()
            }
            return match_info
        except Exception as e:
            print(f"Error scraping match detail: {e}")
            return {'match_id': match_id, 'error': str(e)}
    
    def scrape_squads(self, match_url, match_id):
        try:
            squads_url = match_url.replace('/match/', '/match/squads/')
            response = requests.get(squads_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            soup = BeautifulSoup(response.text, 'html.parser')
            
            squads = {
                'match_id': match_id,
                'team1_squad': self._extract_team_squad(soup, 1),
                'team2_squad': self._extract_team_squad(soup, 2),
                'scraped_at': time.time()
            }
            return squads
        except Exception as e:
            return {'match_id': match_id, 'error': str(e)}
    
    def _extract_title(self, soup):
        title_elem = soup.select_one('h1, .match-title, .fixture-title')
        return title_elem.text.strip() if title_elem else "Unknown Match"
    
    def _extract_venue(self, soup):
        venue_elem = soup.select_one('.venue, .stadium, .match-venue, [class*="venue"]')
        return venue_elem.text.strip() if venue_elem else "Unknown Venue"
    
    def _extract_date(self, soup):
        date_elem = soup.select_one('.match-date, .fixture-date, [class*="date"]')
        return date_elem.text.strip() if date_elem else "Date TBD"
    
    def _extract_time(self, soup):
        time_elem = soup.select_one('.match-time, .fixture-time, [class*="time"]')
        return time_elem.text.strip() if time_elem else "Time TBD"
    
    def _extract_series(self, soup):
        series_elem = soup.select_one('.series-name, .tournament-name, [class*="series"]')
        return series_elem.text.strip() if series_elem else "Unknown Series"
    
    def _extract_team1(self, soup):
        team_elem = soup.select_one('.team1, .team-a, [class*="team-1"]')
        return team_elem.text.strip() if team_elem else "Team A"
    
    def _extract_team2(self, soup):
        team_elem = soup.select_one('.team2, .team-b, [class*="team-2"]')
        return team_elem.text.strip() if team_elem else "Team B"
    
    def _extract_team_squad(self, soup, team_num):
        players = []
        selector = f'.team-{team_num}-players .player, .squad-player'
        player_elems = soup.select(selector)
        for player in player_elems[:15]:
            players.append(player.text.strip())
        return players