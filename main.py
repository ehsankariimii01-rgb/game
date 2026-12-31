while True:
    start = input("Do you want to play? (yes/no): ").strip().lower()

    if start in ("y", "yes"):
        break
    if start in ("n", "no"):
        print("The game was not started.")
        raise SystemExit
    print("Please enter only 'yes' or 'no'.")


questions = [
    {
        "question": "Who is the best football player?",
        "options" : ["A) Messi", "B) Ronaldo", "C) Neymar", "D) Mbappe"],
        "answer"  : "B"
    },
    {
        "question": "What is the best car in the world?",
        "options" : ["A) Benz", "B) Porsche", "C) BMW", "D) Bugatti"],
        "answer"  : "D"
    },
    {
        "question": "What is the most popular country in the world?",
        "options" : ["A) Iran", "B) United States", "C) United Kingdom", "D) Germany"],
        "answer"  : "B"
    }
]
for question in questions:
    print(question["question"])
    for option in question["options"]:
        print(option)
    user_answer = input("Please enter your choice: ")
    if user_answer.upper() == question["answer"]:
        print("Yoohoo!")
    else:
        print("Oops!")