def wants_to_play():
    while True:
        start = input("Do you want to play? (yes/no): ").strip().lower()

        if start in ("y", "yes"):
            return True
        if start in ("n", "no"):
            return False

        print("Please enter only 'yes' or 'no'.")


def get_questions():
    return [
        {
            "question": "Who is the best football player?",
            "options": ["A) Messi", "B) Ronaldo", "C) Neymar", "D) Mbappe"],
            "answer": "B"
        },
        {
            "question": "What is the best car in the world?",
            "options": ["A) Benz", "B) Porsche", "C) BMW", "D) Bugatti"],
            "answer": "D"
        },
        {
            "question": "What is the most popular country in the world?",
            "options": ["A) Iran", "B) United States", "C) United Kingdom", "D) Germany"],
            "answer": "B"
        }
    ]


def ask_question(question):
    print(question["question"])

    for option in question["options"]:
        print(option)

    user_answer = input("Please enter your choice: ").strip().upper()

    if user_answer == question["answer"]:
        print("Yoohoo!")
    else:
        print("Oops!")


def play_game():
    if not wants_to_play():
        print("The game was not started.")
        return

    for question in get_questions():
        ask_question(question)


play_game()