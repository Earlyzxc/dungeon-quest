import os
import discord
import json
from dotenv import load_dotenv

LEADERBOARD_FILE = "leaderboard.json"



load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content == "!ping":
        await message.channel.send("pong")
    if message.content == "!hello":
        await message.channel.send(f"Hello, {message.author.name}!")
    if message.content == "!leaderboard":
        try:
            with open(LEADERBOARD_FILE, 'r') as file:
                leaderboard = json.load(file) 
        except (json.JSONDecodeError, FileNotFoundError):
            leaderboard = []
        if not leaderboard:
            await message.channel.send("No players yet.")
            return
        ranked = sorted(leaderboard, key=lambda p: (p['level'], p['gold']), reverse=True)[:10]

        text = "**Leaderboard**\n"
        for rank, p in enumerate(ranked, start=1):
            text = text + f"{rank}. {p['name']} level - {p['level']} - {p['gold']} gold\n"
        await message.channel.send(text)
        
client.run(TOKEN)