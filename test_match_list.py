from scrappers.match_list import MatchListScraper

scraper = MatchListScraper()
matches = scraper.get_upcoming_matches()

print(f"Found {len(matches)} matches\n")

for match in matches[:10]:
    print(f"Title: {match['match_title']}")
    print(f"URL: {match['match_url']}")
    print(f"ID: {match['match_id']}")
    print()