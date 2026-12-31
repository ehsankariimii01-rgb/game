import time
import msvcrt


def wants_to_play():
    while True:
        start = input("Do you want to play? (yes/no): ").strip().lower()

        if start in ("y", "yes"):
            return True
        if start in ("n", "no"):
            return False

        print("Please enter only 'yes' or 'no'.")


def get_players():
    player1 = input("Enter name of Player 1: ").strip() or "Player 1"
    player2 = input("Enter name of Player 2: ").strip() or "Player 2"
    return [player1, player2]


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


def get_answer_with_timeout(timeout=8):
    answer = ""
    start_time = time.perf_counter()

    print("Answer: ", end="", flush=True)

    while True:
        elapsed_time = time.perf_counter() - start_time

        if elapsed_time >= timeout:
            print("\nTime is up!")
            return None, elapsed_time

        if msvcrt.kbhit():
            character = msvcrt.getwch()

            if character in ("\r", "\n"):
                print()
                return answer.strip().upper(), time.perf_counter() - start_time

            if character == "\b":
                if answer:
                    answer = answer[:-1]
                    print("\b \b", end="", flush=True)
            else:
                answer += character
                print(character, end="", flush=True)


def ask_question(question, player):
    print(f"\n{player}'s turn")
    print(question["question"])

    for option in question["options"]:
        print(option)

    answer, elapsed_time = get_answer_with_timeout()

    if answer is None:
        print("No points.")
        return 0

    if answer != question["answer"]:
        print("Oops!")
        print(f"Answer time: {elapsed_time:.2f} seconds")
        return 0

    if elapsed_time <= 5:
        print("Yoohoo!")
        print(f"10 points! Answer time: {elapsed_time:.2f} seconds")
        return 10

    print("Yoohoo!")
    print(f"5 points! Answer time: {elapsed_time:.2f} seconds")
    return 5


def show_winner(players, scores):
    print("\nFinal scores:")
    print(f"{players[0]}: {scores[0]} points")
    print(f"{players[1]}: {scores[1]} points")

    if scores[0] > scores[1]:
        print(f"{players[0]} wins!")
    elif scores[1] > scores[0]:
        print(f"{players[1]} wins!")
    else:
        print("It's a tie!")


def play_turn(player, question, score):
    print(f"\n--- {player}'s turn ---")
    score += ask_question(question, player)
    return score


def play_game():
    if not wants_to_play():
        print("The game was not started.")
        return

    players = get_players()
    scores = [0, 0]
    for question in get_questions():
        for current_player, player in enumerate(players):
            scores[current_player] = play_turn(
                player,
                question,
                scores[current_player]
            )

    show_winner(players, scores)


play_game()