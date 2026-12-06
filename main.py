
from models import QuizSession, Deck
from storage import (
    load_decks,
    save_result,
    get_player_stats,
    save_deck
)
from api import fetch_questions


# Display player statistics
def show_stats(player_name):
    results = get_player_stats(player_name)

    if not results:
        print("\nNo quiz history found!")
        return

    print("\n========== MY STATS ==========")

    decks = {}

    for result in results:
        deck_name = result["deck"]

        if deck_name not in decks:
            decks[deck_name] = {
                "attempts": 0,
                "best_score": 0,
                "total": result["total"]
            }

        decks[deck_name]["attempts"] += 1

        if result["score"] > decks[deck_name]["best_score"]:
            decks[deck_name]["best_score"] = result["score"]

    for name, stats in decks.items():
        print("\nDeck:", name)
        print("Attempts:", stats["attempts"])
        print("Best Score:", stats["best_score"], "/", stats["total"])


# Play a local quiz
def play_local_quiz(player_name):
    decks = load_decks()

    print("\nAvailable Decks:")

    for i, deck in enumerate(decks, start=1):
        print(f"{i}. {deck.name}")

    deck_choice = input("\nChoose a deck number: ").strip()

    if not deck_choice.isdigit():
        print("Please enter a valid number!")
        return

    deck_index = int(deck_choice) - 1

    if 0 <= deck_index < len(decks):
        selected_deck = decks[deck_index]

        session = QuizSession(selected_deck)
        result = session.play()

        save_result(player_name, result)

        print("\nYour progress has been saved!")

    else:
        print("Invalid deck selection!")


# Play an online quiz
def online_quiz(player_name):

    amount_input = input(
        "\nEnter number of questions (5-10): "
    ).strip()

    if not amount_input.isdigit():
        print("Please enter a valid number!")
        return

    amount = int(amount_input)

    if amount < 5 or amount > 10:
        print("Please choose between 5 and 10 questions!")
        return

    print("\nChoose Difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty_choice = input(
        "\nEnter your choice: "
    ).strip()

    difficulties = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    if difficulty_choice not in difficulties:
        print("Invalid difficulty!")
        return

    difficulty = difficulties[difficulty_choice]

    print("\nFetching questions from Open Trivia DB...")

    questions = fetch_questions(amount, difficulty)

    if not questions:
        print("\nOnline quiz unavailable.")
        print("You can continue with your local decks.")
        return

    print("\nQuestions fetched successfully!")

    question_data = [
        {
            "text": q.text,
            "answer": q.answer,
            "choices": q.choices
        }
        for q in questions
    ]

    online_deck = Deck(
        f"Online Quiz - {difficulty.title()}",
        question_data
    )

    session = QuizSession(online_deck)

    result = session.play()

    save_result(player_name, result)

    print("\nYour online quiz progress has been saved!")

    save_choice = input(
        "\nDo you want to save this quiz as a new deck? (y/n): "
    ).strip().lower()

    if save_choice == "y":
        deck_name = input("Enter a name for your new deck: ").strip()

        if deck_name:
            online_deck.name = deck_name
            save_deck(online_deck)

            print("\nNew deck saved successfully!")
        else:
            print("Deck name cannot be empty.")

    print("\nOnline quiz completed!")


# Main program
def main():

    print("================================")
    print("       QUIZCRAFT APP")
    print("  Flashcard & Quiz Trainer")
    print("================================")

    player_name = input("\nEnter your name: ").strip()

    if not player_name:
        player_name = "Guest"

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Choose Deck and Play Quiz")
        print("2. View My Stats")
        print("3. Online Quiz")
        print("4. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            play_local_quiz(player_name)

        elif choice == "2":
            show_stats(player_name)

        elif choice == "3":
            online_quiz(player_name)

        elif choice == "4":
            print("\nThank you for using QuizCraft!")
            print("Goodbye", player_name, "!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
