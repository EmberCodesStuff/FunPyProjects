# basic code, by me, optimization with an agent

import turtle
from random import randint  

turtle.bgcolor("black")
turtle.colormode(255)
turtle.pencolor(randint(0, 255), randint(0, 255), randint(0, 255))

# SPEED BOOST
turtle.tracer(0, 0)
turtle.hideturtle()

turtle.penup()
turtle.seth(90)
turtle.backward(250)
turtle.pendown()
turtle.speed(0)
turtle.screensize(1800, 1800)

turtle.pensize(2)
start = 250
deduction = 1.25
angle = 25
minimum = 12.5

def createFractal(distance):
    if distance > minimum:
        newDist = distance / deduction
        turtle.forward(distance)
        
        turtle.right(angle)
        createFractal(newDist)
        
        turtle.left(angle * 2)
        createFractal(newDist)
        
        turtle.right(angle)
        turtle.backward(distance)

createFractal(start)

# FINAL UPDATE
turtle.update()
turtle.done()
