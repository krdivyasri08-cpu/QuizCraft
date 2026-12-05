
from models import QuizSession
from storage import load_decks, save_result, get_player_stats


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


# Main program
def main():
    print("================================")
    print("       QUIZCRAFT APP")
    print("  Flashcard & Quiz Trainer")
    print("================================")

    player_name = input("\nEnter your name: ").strip()

    if not player_name:
        player_name = "Guest"

    decks = load_decks()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose Deck and Play Quiz")
        print("2. View My Stats")
        print("3. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            print("\nAvailable Decks:")

            for i, deck in enumerate(decks, start=1):
                print(f"{i}. {deck.name}")

            deck_choice = input("\nChoose a deck number: ").strip()

            if not deck_choice.isdigit():
                print("Please enter a valid number!")
                continue

            deck_index = int(deck_choice) - 1

            if 0 <= deck_index < len(decks):
                selected_deck = decks[deck_index]

                session = QuizSession(selected_deck)

                result = session.play()

                save_result(player_name, result)

                print("\nYour progress has been saved!")

            else:
                print("Invalid deck selection!")

        elif choice == "2":
            show_stats(player_name)

        elif choice == "3":
            print("\nThank you for using QuizCraft!")
            print("Goodbye", player_name, "!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
