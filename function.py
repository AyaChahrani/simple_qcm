#les function
def read_questions(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()
    return lines       #qui return une liste contient le contenu de fichier

def extract_questions(lines):
    questions = []
    for line in lines:
        if line.startswith('Q:'):
            question_text = line[2:].strip()
            questions.append(question_text)

    return questions       #return une liste qui contient les questions

def extract_choices(lines):
    all_choices = []  
    current_choices = []  
    correct_answers = []  

    for line in lines:
        if line.startswith('R:'):
            # Assuming that each set of choices ends with the correct answer
            all_choices.append(current_choices)
            current_choices = []  # Reset for the next set of choices
            correct_answers.append(line[2])  

        elif not line.startswith('Q:'):
            # Collect choices for the current question
            choice = line.strip()
            if choice:  # Check if the choice is not empty
                current_choices.append(choice)

    return all_choices, correct_answers
