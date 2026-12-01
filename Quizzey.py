from random import choice
from random import randrange
from turtle import *

questions = [
            "Name a mammal living in the ocean",
            "Name any one of the colours in the rainbow",
            "Name any one citrus fruit",
            "Name a sport in which you use a racquet",
            "Name a planet from our solar system"
            ]

global answers

answers = {
    "Name a mammal living in the ocean": [
        "whale", "dolphin", "porpoise", "seal", "walrus", "otter", "manatee"
    ],
    "Name any one of the colours in the rainbow": [
        "red", "orange", "yellow", "green", "blue", "indigo", "violet"
    ],
    "Name any one citrus fruit": [
        "lemon", "lime", "orange", "grapefruit", "pomelo", "tangerine"
    ],
    "Name a sport in which you use a racquet": [
        "tennis", "badminton", "squash", "racquetball", "pickleball"
    ],
    "Name a planet from our solar system": [
        "mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"
    ]
}


def searchForAnswers(array, target):
    left = 0
    right = len(array) - 1
    
    while left <= right:
        mid = (left + right) // 2
        middleElement = array[mid]
        
        if middleElement == target:
            return answers[middleElement]
        elif middleElement > target:
            right = mid - 1
        else:
            left = mid + 1
    return "ERROR"



def correctAnswer(question, userAnswer):
    if question not in questions: return "ERROR"
    Qanswers = searchForAnswers(sorted(answers.keys()), question)
    if Qanswers == "ERROR": return "ERROR"
    
    if userAnswer.lower() in Qanswers:
        return True
    else:
        return False

def drawPrize():
    speed(1000)
    colormode(255)
    bgcolor("black")
    color(randrange(0, 255), randrange(0, 255), randrange(0, 255))
    
    for _ in range(36):
        for _ in range(36):
            forward(10)
            left(10)
        left(10)
    done()

points = 0

print("Welcome to the VERY Cool Quiz!")
print("We will ask you 3 questions! Get them all right and you will get a special prize...")
print()

question = choice(questions)
print(f"First Question... {question}")
if correctAnswer(question, input()):
    print("GREAT JOB!")
    points += 1
    print()
else:
    print("OOP! No prize for you! But you can try more questions!")
    print()
    
question = choice(questions)
print(f"Second Question... {question}")
if correctAnswer(question, input()):
    print("AWESOME!")
    points += 1
    print()
else:
    print("OOP! No prize for you! But you can try more questions!")
    print()

question = choice(questions)
print(f"THIRD Question... {question}")
if correctAnswer(question, input()):
    print("EPIC!")
    points += 1
    print()
else:
    print("OOP! No prize for you! But you can try more questions!")
    print()
    
if points == 3:
    print("YOU GOT THEM ALL CORRECT! HERES YOUR PRIZE!")
    drawPrize()
else:
    print("Well, maybe try again...")
