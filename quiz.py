import json
import random

def load_questions():
    with open("questions.json", "r") as f:
        return json.load(f)

def run_quiz():
    questions = load_questions()
    score = 0
    
    random.shuffle(questions)
    
    for q in questions:
        print("\nQ:", q["question"])
        for i, opt in enumerate(q["options"], 1):
            print(f"{i}. {opt}")
        
        answer = int(input("Enter option number (1-4): "))
        if q["options"][answer-1] == q["answer"]:
            print("✔ Correct!")
            score += 1
        else:
            print("✘ Wrong!")
            print("Correct:", q["answer"])
    
    print("\nFinal Score:", score, "/", len(questions))

run_quiz()
