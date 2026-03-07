import requests

# This script fetches trivia questions from an API and stores them in a variable.

parameters = {
    "amount": "10",
    "type": "boolean",
    "category": "18",  # Category 18 is Science: Computers
}

# 1. Create a fallback list of questions just in case the API fails
fallback_question_data = [
    {"question": "The logo for Snapchat is a Bell.", "correct_answer": "False"},
    {
        "question": "In computing, a pointer is a programming language object that stores the memory address of another value.",
        "correct_answer": "True",
    },
    {"question": "Linus Torvalds created Linux and Git.", "correct_answer": "True"},
    {
        "question": "Ada Lovelace is often considered the first computer programmer.",
        "correct_answer": "True",
    },
    {
        "question": "HTML stands for Hypertext Markup Language.",
        "correct_answer": "True",
    },
]

try:
    # 2. Attempt to connect to the API
    connection = requests.get(
        "https://opentdb.com/api.php", params=parameters, timeout=5
    )
    connection.raise_for_status()
    data = connection.json()

    # 3. OpenTDB returns a 'response_code' of 0 if successful
    if data.get("response_code") == 0:
        question_data = data["results"]
    else:
        print("API returned an invalid response. Using offline fallback questions.")
        question_data = fallback_question_data
except requests.exceptions.RequestException as e:
    # 4. Catch any network errors (no internet, timeout, server down)
    print(f"Network error: {e}")
    print("Failed to fetch live trivia. Using offline fallback questions.")
    question_data = fallback_question_data
