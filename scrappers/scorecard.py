import requests
from bs4 import BeautifulSoup

class ScorecardScraper:
    def __init__(self):
        self.base_url = "https://crex.com"
    
    def scrape_scorecard(self, match_url, match_id):
        scorecard_url = match_url.replace('/match/', '/match/scorecard/')
        try:
            response = requests.get(scorecard_url, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            soup = BeautifulSoup(response.text, 'html.parser')
            
            scorecard_data = {
                'match_id': match_id,
                'team1_innings': self._extract_innings(soup, 1),
                'team2_innings': self._extract_innings(soup, 2),
                'batting_stats': self._extract_batting_stats(soup),
                'bowling_stats': self._extract_bowling_stats(soup),
                'fall_of_wickets': self._extract_fall_of_wickets(soup)
            }
            return scorecard_data
        except Exception as e:
            print(f"Error scraping scorecard: {e}")
            return {'match_id': match_id, 'error': str(e)}
    
    def _extract_innings(self, soup, innings_num):
        innings_data = {
            'team_name': '',
            'runs': 0,
            'wickets': 0,
            'overs': 0.0
        }
        try:
            innings_selector = f'.innings-{innings_num}, .innings: nth-of-type({innings_num})'
            innings_elem = soup.select_one(innings_selector)
            if innings_elem:
                score_text = innings_elem.select_one('.total-score')
                if score_text:
                    parts = score_text.text.strip().split('/')
                    innings_data['runs'] = parts[0] if parts else 0
                    innings_data['wickets'] = parts[1] if len(parts) > 1 else 0
        except:
            pass
        return innings_data
    
    def _extract_batting_stats(self, soup):
        batsmen = []
        rows = soup.select('.batting-table tr, .batsman-row, table tr')
        for row in rows[1:20]:
            cols = row.find_all('td')
            if len(cols) >= 5:
                batsmen.append({
                    'name': cols[0].text.strip() if len(cols) > 0 else "",
                    'runs': cols[1].text.strip() if len(cols) > 1 else "",
                    'balls': cols[2].text.strip() if len(cols) > 2 else "",
                    'fours': cols[3].text.strip() if len(cols) > 3 else "",
                    'sixes': cols[4].text.strip() if len(cols) > 4 else "",
                    'strike_rate': cols[5].text.strip() if len(cols) > 5 else ""
                })
        return batsmen
    
    def _extract_bowling_stats(self, soup):
        bowlers = []
        rows = soup.select('.bowling-table tr, .bowler-row, table tr')
        for row in rows[1:20]:
            cols = row.find_all('td')
            if len(cols) >= 6:
                bowlers.append({
                    'name': cols[0].text.strip() if len(cols) > 0 else "",
                    'overs': cols[1].text.strip() if len(cols) > 1 else "",
                    'maidens': cols[2].text.strip() if len(cols) > 2 else "",
                    'runs': cols[3].text.strip() if len(cols) > 3 else "",
                    'wickets': cols[4].text.strip() if len(cols) > 4 else "",
                    'economy': cols[5].text.strip() if len(cols) > 5 else ""
                })
        return bowlers
    
    def _extract_fall_of_wickets(self, soup):
        fow_elem = soup.select_one('.fall-of-wickets, .fow, [class*="wicket-fall"]')
        if fow_elem:
            return fow_elem.text.strip().split(',')
        return []