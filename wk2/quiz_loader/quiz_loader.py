import json
import os

# helper to get the latest question number and use the next number to add the question
# added load_questions() function since it was observed that we load the question for each function, so we just create function for that

def load_questions():
    try:
        with open("questions.json","r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    
def get_question_size():
    try:
        y = load_questions()
        return len(y)
    
    except FileNotFoundError:
        return 0

def read_questions():

    try:
        y = load_questions()
        
        for i in range(int(get_question_size())):
            num = i + 1
            print(y[f"{num}"])

    except FileNotFoundError:
        print("File not Found.")

                                           
def add_question(question):
    try:
        with open("questions.json","r") as f:
            data = json.load(f)
        
        question_number = int(get_question_size()) + 1

        # removed the line for delete questions.json since it will be overwritten naman sa baba

        data[f"{question_number}"] = question.strip()

        with open("questions.json","w", encoding="UTF-8") as f:
            json.dump(data,f,indent=4)
        
        print(f"{question} was added.")

    except FileNotFoundError:
        print("File not Found.")

print("1. Read questions")
print("2. Add a question")

while True:
    try:
        inp = int(input("What do you wanna do"))

        if inp < 1 or inp > 2:
            print("Please enter 1 or 2 only")
            continue
        else:
            match inp:
                case 1:
                    print("Here are the questions")
                    read_questions()
                case 2:
                    question = input("What question do you wanna add? ")
                    add_question(question)
                case 3:
                    print("Exiting system, goodbye!")
                    break

    except ValueError:
        print("Please enter a valid input.")