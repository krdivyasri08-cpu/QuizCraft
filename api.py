
import requests
import random
import html

from models import Question


def fetch_questions(amount, difficulty=None):

    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if data["response_code"] != 0:
            print("Unable to fetch questions from API.")
            return []

        questions = []

        for item in data["results"]:

            text = html.unescape(item["question"])

            answer = html.unescape(item["correct_answer"])

            choices = [
                html.unescape(option)
                for option in item["incorrect_answers"]
            ]

            choices.append(answer)

            random.shuffle(choices)

            question = Question(
                text,
                answer,
                choices
            )

            questions.append(question)

        return questions

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        return []

    except requests.exceptions.RequestException:
        print("No internet connection. Using local decks.")
        return []

    except (ValueError, KeyError, TypeError):
        print("Invalid API response.")
        return []
