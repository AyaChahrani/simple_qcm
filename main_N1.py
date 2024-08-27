#niveau 1

import tkinter as tk
from tkinter import StringVar
import function


def disableButtons(state):
    for option_button in options_buttons:
        option_button['state'] = state

def checkAnswer(radio):
    global correct, index

    correct_answer = correct_answers[index][0]  # Extract the first character

    if radio['text'][0] == correct_answer:
        correct += 1

    disableButtons('disable')
    index += 1
    updateScoreLabel(correct)

def updateScoreLabel(score):
    score_label['text'] = f"Score: {score}"

def displayNextQuestion():
    global index, correct

    if button_next['text'] == 'Restart The Quiz':
        correct = 0
        index = 0
        question_label['bg'] = '#4CAF50'
        button_next['text'] = 'Next'

    if index == len(options):
        question_label['text'] = f"Final Score: {correct} / {len(questions)}"
        button_next['text'] = 'Restart The Quiz'
        question_label['bg'] = '#3498db' if correct >= len(options) / 2 else '#e74c3c'
    else:
        question_label['text'] = questions[index]

        disableButtons('normal')
        opts = options[index]
        for i, option_button in enumerate(options_buttons):
            option_button['text'] = opts[i]
            variables[i].set(opts[i])

        if index == len(options) - 1:
            button_next['text'] = 'Check the Results'


    
# Initialize Tkinter window
root = tk.Tk()
root.geometry('800x600')  # Set the window size
root.title('Quiz Application_niveau 1')  # Set the title of the window


# modifier ici le chemin 
filename = 'C:\\Users\\T470\\Desktop\\s3\\quizgame\\niveau1 et niveau2 avec interface\\questions.txt'
lines = function.read_questions(filename)
questions = function.extract_questions(lines)
options, correct_answers = function.extract_choices(lines)

frame = tk.Frame(root, padx=20, pady=20, bg='#F8F8F8')
question_label = tk.Label(frame, height=5, width=60, bg='#088C77', fg="#fff",
                          font=('Arial', 18), wraplength=600)

variables = [StringVar(frame) for _ in range(4)]
options_buttons = [tk.Radiobutton(frame, bg="#F8F8F8", variable=variables[i], font=('Arial', 16),
                                  command=lambda i=i: checkAnswer(options_buttons[i])) for i in range(4)]

score_label = tk.Label(frame, text="Score: 0", font=('Arial', 14), bg='#F8F8F8', fg='#333333')

button_next = tk.Button(frame, text='Next', bg='#A4E5C1', font=('Arial', 16),
                        command=lambda: displayNextQuestion())

frame.pack(fill="both", expand="true")
question_label.grid(row=0, column=0, pady=(10, 20))
score_label.grid(row=1, column=0, pady=(0, 10))

for i, option_button in enumerate(options_buttons):
    option_button.grid(sticky='W', row=i + 2, column=0, padx=10, pady=5)

button_next.grid(row=6, column=0, pady=(20, 0))

index = 0
correct = 0

displayNextQuestion()

root.mainloop()
