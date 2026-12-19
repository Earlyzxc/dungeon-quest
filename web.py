from flask import Flask, render_template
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
    return render_template("board.html", players=ranked)


if __name__ == "__main__":
    app.run(debug=True)