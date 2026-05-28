from flask import Flask, render_template, jsonify
from scrappers.db_handler import MongoDBHandler
from datetime import datetime

app = Flask(__name__)
db = MongoDBHandler()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/matches')
def get_matches():
    matches = db.get_all_matches()
    for match in matches:
        if '_id' in match:
            match['_id'] = str(match['_id'])
    return jsonify(matches)

@app.route('/api/live')
def get_live():
    live_scores = list(db.live_scores.find().sort('timestamp', -1).limit(20))
    for score in live_scores:
        if '_id' in score:
            score['_id'] = str(score['_id'])
    return jsonify(live_scores)

@app.route('/api/scorecards')
def get_scorecards():
    scorecards = list(db.scorecards.find().limit(10))
    for card in scorecards:
        if '_id' in card:
            card['_id'] = str(card['_id'])
    return jsonify(scorecards)

if __name__ == '__main__':
    app.run(debug=True, port=5000)