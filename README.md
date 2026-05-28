# Cricket Scraper System

A web scraping system that extracts cricket match information from CREX website and saves it to MongoDB.

## Features

- Scrapes upcoming match list from CREX schedule page
- Extracts match titles and match URLs
- Supports dynamic content loading using Selenium
- Saves all data to MongoDB database
- Includes web dashboard for viewing matches

## Tech Stack

- Python 3.10+
- Selenium - Dynamic web scraping
- BeautifulSoup4 - HTML parsing
- MongoDB - Database storage
- Flask - Web dashboard
- Edge WebDriver - Browser automation

## Setup Instructions

### 1. Install MongoDB

Download from: https://www.mongodb.com/try/download/community

Install with default settings. MongoDB will run as a Windows service.

### 2. Clone Repository

```bash
git clone https://github.com/kunwar418/cricket-scraper.git
cd cricket-scraper
```
### 3. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```
### 4. Install Dependencies
```bash
pip install -r requirements.txt
```
```bash
python main.py
```
## Project Structure
```
cricket-scraper/
├── scrappers/
│   ├── match_list.py
│   ├── match_detail.py
│   ├── live_score.py
│   ├── scorecard.py
│   └── db_handler.py
├── models/
│   └── schemas.py
├── templates/
│   └── index.html
├── main.py
├── app.py
├── requirements.txt
└── README.md
```
## Output Example
```
Found 20 matches

Processing: GG vs NN, 11th T10, UP T10 2026
  Saved match info
  Saved squads

Completed! Saved 20 matches to MongoDB
```
## Requirements
```
requests
beautifulsoup4
pymongo
selenium
webdriver-manager
flask
lxml

```
