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

screen.onclick(t.goto)


def draw_dot(x, y):
  t.penup()
  t.goto(x, y)
  t.dot(20, "red")

screen.onclick(draw_dot)

screen.listen()

turtle.done()