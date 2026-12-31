import tkinter as tk
from tkinter import messagebox

questions = [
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

root = tk.Tk()
root.title("Quiz Game")
root.geometry("420x300")

current_question = 0
selected_answer = tk.StringVar()

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    wraplength=380,
    justify="left"
)
question_label.pack(pady=20)

option_buttons = []


def load_question():
    if current_question >= len(questions):
        messagebox.showinfo("Finished", "The quiz is finished!")
        root.destroy()
        return

    selected_answer.set("")
    question = questions[current_question]
    question_label.config(text=question["question"])

    for button, option in zip(option_buttons, question["options"]):
        button.config(text=option, value=option[0])


def submit_answer():
    global current_question

    if not selected_answer.get():
        messagebox.showwarning("Warning", "Please select an answer.")
        return

    question = questions[current_question]

    if selected_answer.get() == question["answer"]:
        messagebox.showinfo("Result", "Yoohoo!")
    else:
        messagebox.showinfo("Result", "Oops!")

    current_question += 1
    load_question()


for _ in range(4):
    button = tk.Radiobutton(
        root,
        text="",
        variable=selected_answer,
        font=("Arial", 12)
    )
    button.pack(anchor="w", padx=40)
    option_buttons.append(button)

submit_button = tk.Button(
    root,
    text="Submit",
    command=submit_answer,
    font=("Arial", 12),
    width=12
)
submit_button.pack(pady=20)

load_question()
root.mainloop()