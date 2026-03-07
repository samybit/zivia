import requests

# This script fetches trivia questions from an API and stores them in a variable.

parameters = {
    "amount": "10",
    "type": "boolean",
    "category": "18",
}

connection = requests.get("https://opentdb.com/api.php", params=parameters)
connection.raise_for_status()
data = connection.json()

question_data = data["results"]
