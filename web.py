from flask import Flask
import json

LEADERBOARD_FILE = "leaderboard.json"

app = Flask(__name__)
@app.route("/")
def home():
    try:
        with open(LEADERBOARD_FILE, 'r') as file:
            leaderboard = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        leaderboard = []

    if not leaderboard:
        return "<h1>Leaderboard</h1><p>No players yet.</p>"

    ranked = sorted(leaderboard, key=lambda p: (p['level'], p['gold']), reverse=True)
    html = "<h1>Dungeon Quest Leaderboard</h1><table><tr><th>Rank</th><th>Name</th><th>Level</th><th>Gold</th></tr>"
    for rank, p in enumerate(ranked, start=1):
        html = html + f"<tr><td>{rank}</td><td>{p['name']}</td><td>{p['level']}</td><td>{p['gold']}</td></tr>"
    html = html + "</table>"
    return html


if __name__ == "__main__":
    app.run(debug=True)