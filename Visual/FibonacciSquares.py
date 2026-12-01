import turtle

turtle.hideturtle()
turtle.speed(50)
turtle.clearscreen()
turtle.bgcolor("black")
turtle.pencolor("gold")
turtle.pensize(4)

def findFibTill(till):
    if till < 0: return {}
    fibNumbers = {0: 0, 1: 1}
    for i in range(2, till + 1):
        fibNumbers[i] = fibNumbers[i-1] + fibNumbers[i-2]
    return fibNumbers

sequences = int(input())
scale = 4
fibonachiNumbers = findFibTill(sequences)

def draw(distance):
    for f in range(6):
        turtle.forward(distance * 3)
        if f < 5: turtle.right(90)

for i in fibonachiNumbers:
    value = fibonachiNumbers[i]
    if value == 0:
        continue
    draw(value * scale)

turtle.done()
