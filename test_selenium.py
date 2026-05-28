# test_selenium.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.edge.service import Service
import time

options = Options()
options.add_argument('--headless=new')
options.add_argument('--window-size=1920,1080')

driver = webdriver.Edge(
    service=Service(EdgeChromiumDriverManager().install()),
    options=options
)

driver.get("https://crex.com/schedule")

# Wait for the dynamic content to load
time.sleep(5)

print(f"Page Title: {driver.title}")

# Find all links on the page
all_links = driver.find_elements(By.TAG_NAME, "a")
print(f"\nTotal links found: {len(all_links)}")

# Print the first 30 links to see the structure
print("\n--- First 30 Links (Text and Href) ---")
for i, link in enumerate(all_links[:30]):
    text = link.text.strip()
    href = link.get_attribute('href')
    print(f"{i+1}. Text: '{text}' -> Href: {href}")

# Specifically search for links that look like match fixtures
match_links = []
for link in all_links:
    href = link.get_attribute('href')
    # Look for links containing common patterns
    if href and ('/match/' in href or '/fixture/' in href or 'match-detail' in href):
        match_links.append(link)
        print(f"\nFound a match link: {link.text.strip()} -> {href}")

print(f"\nTotal potential match links found: {len(match_links)}")

driver.quit()