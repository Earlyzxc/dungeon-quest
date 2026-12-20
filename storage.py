import json

SAVE_FILE = "save.json"
HISTORY_FILE = "history.json"
LEADERBOARD_FILE = 'leaderboard.json'

def update_board(board, name, level, gold):
    for entry in board:
        if entry['name'] == name:
            entry['level'] = level
            entry['gold'] = gold
            return
    board.append({"name": name, "level": level, "gold": gold})
    
def load_json(filename, default):
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return default
    
def save_json(filename, data):
        with open(filename, 'w') as file:
            json.dump(data, file)