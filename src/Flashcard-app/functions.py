import json
from pathlib import Path
import random

flashcard_data_path = Path(__file__).resolve().parents[2] / "data" / "data.json"

def menu():
    print("\n---- Python Flashcards -----\n")
    print("1. New flashcard")
    print("2. Exit\n")
    print("----------------------------\n")

def new_flashcard():
    with open(flashcard_data_path, "r") as f:
        flashcards = json.load(f)

    card = random.choice(flashcards)
    card_answer = card["Card_answer"]

    print("\n" + card["Question"])
    for option, text in card["Answers"].items():
        print(f"{option}. {text}")

    user_answer = input("Enter answer: ").upper()
    if user_answer == card_answer:
        print("\nCorrect!\n")
    else:
        print("\nIncorrect.\n")