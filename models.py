
from datetime import datetime


class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, answer):
        return answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                q["text"],
                q["answer"],
                q.get("choices")
            )
            for q in questions
        ]


class QuizSession:
    def __init__(self, deck):
        self.deck = deck

    def play(self):
        score = 0

        print("\nWelcome to", self.deck.name, "Quiz!")
        print("-----------------------------")

        for question in self.deck.questions:
            print("\n" + question.text)

            if question.choices:
                letters = ["A", "B", "C", "D"]

                for i, choice in enumerate(question.choices):
                    print(f"{letters[i]}) {choice}")

                answer = input("Enter your answer (A/B/C/D): ").strip().upper()

                if answer in letters[:len(question.choices)]:
                    answer = question.choices[letters.index(answer)]
                else:
                    answer = ""

            else:
                answer = input("Enter your answer: ")

            if question.check(answer):
                print("Correct!")
                score += 1
            else:
                print("Wrong answer!")

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": len(self.deck.questions),
            "date": datetime.now().isoformat()
        }

        print("\nYour Score:", score, "/", len(self.deck.questions))

        return result
