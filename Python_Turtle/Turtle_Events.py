import turtle
import pyautogui
import time

t = turtle.Turtle()

screen = turtle.Screen()

def moveforward():
    t.forward(50)

def moveleft():
    t.left(90)

def moveright():
    t.right(90)

def moveback():
    t.back(50)


screen.onkey(moveforward, "Up")
screen.onkey(moveleft, "Left")
screen.onkey(moveright, "Right")
screen.onkey(moveback, "Down")
screen.listen()

turtle.done()