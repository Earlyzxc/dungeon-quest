# Dungeon Quest

A text-based RPG where an adventurer travels around the world and defeats monsters. Built in Python as a learning project, one phase at a time.

## Phases
- [x] Phase 1: Core (player name, HP, gold, main menu)
- [x] Phase 2: Battles (random monsters, attacks, critical hits, flee)
- [x] Phase 3: Loot and inventory
- [x] Phase 4: Leveling (EXP and stats)
- [x] Phase 5: Classes and OOP (Player, Monster, Item)
- [x] Phase 6: Save and load
- [x] Phase 7: Data and charts
- [x] Phase 8: Leaderboard website
- [x] Phase 9: Discord or Telegram bot

## How to run

1. Download or clone this repository.
2. Open a terminal and go to the project folder.
3. Run the game:

```
pip install matplotlib flask
pip install discord.py python-dotenv
python main.py        # play the game
python web.py         # show the leaderboard at http://127.0.0.1:5000
python bot.py      # needs a .env file with DISCORD_TOKEN
```