
import json
import os
from pathlib import Path

from models import Deck


PROJECT_DIR = Path(__file__).resolve().parent
DECKS_FILE = PROJECT_DIR / "decks.json"
PROGRESS_FILE = PROJECT_DIR / "progress.json"


# Load all quiz decks
def load_decks():
    with open(DECKS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    decks = []

    for item in data["decks"]:
        deck = Deck(item["name"], item["questions"])
        decks.append(deck)

    return decks


# Load player progress
def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=4)

        return {}

    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Save quiz result
def save_result(player_name, result):
    progress = load_progress()

    if player_name not in progress:
        progress[player_name] = []

    progress[player_name].append(result)

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)


# Get player statistics
def get_player_stats(player_name):
    progress = load_progress()

    return progress.get(player_name, [])


# Save a new online quiz deck
def save_deck(deck):
    with open(DECKS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    new_deck = {
        "name": deck.name,
        "questions": [
            {
                "text": question.text,
                "answer": question.answer,
                "choices": question.choices
            }
            for question in deck.questions
        ]
    }

    data["decks"].append(new_deck)

    with open(DECKS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
