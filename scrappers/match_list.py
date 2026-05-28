import requests
from bs4 import BeautifulSoup
import time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service

class MatchListScraper:
    def __init__(self):
        self.base_url = "https://crex.com"
        self.schedule_url = "https://crex.com/schedule"
    
    def get_upcoming_matches(self):
        matches = []
        try:
            options = Options()
            options.add_argument('--headless=new')
            options.add_argument('--window-size=1920,1080')
            
            driver = webdriver.Edge(
                service=Service(EdgeChromiumDriverManager().install()),
                options=options
            )
            
            driver.get(self.schedule_url)
            time.sleep(5)
            
            all_links = driver.find_elements(By.TAG_NAME, "a")
            
            for link in all_links:
                href = link.get_attribute('href')
                match_title = link.text.strip()
                
                if href and 'cricket-live-score' in href and match_title and len(match_title) > 5:
                    match_id_match = re.search(r'updates-([A-Z0-9]+)$', href)
                    match_id = match_id_match.group(1) if match_id_match else str(int(time.time()))
                    
                    matches.append({
                        'match_title': match_title,
                        'match_url': href,
                        'match_id': match_id,
                        'scraped_at': time.time()
                    })
            
            driver.quit()
            return matches[:20]
        except Exception as e:
            print(f"Error: {e}")
            return []
    
    def get_match_ids(self):
        return self.get_upcoming_matches()