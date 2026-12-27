import turtle

red = turtle.Turtle()
red.color("red")

blue = turtle.Turtle()
blue.color("blue")

blue.left(90)
red.forward(100)
blue.forward(100)

t = turtle.Turtle()
screen = turtle.Screen()

def move():
  t.forward(5)
  t.left(5)
  screen.ontimer(move, 50)

move()
screen.tracer(0)

for i in range(36):
  t.forward(120)
  t.backward(120)
  t.left(10)

screen.update()

turtle.done()

import turtle
import random

def racer(color, y):
  t = turtle.Turtle()
  t.color(color)
  t.shape("turtle")
  t.penup()
  t.goto(-150, y)
  t.pendown()
  return t

red = racer("red", 30)
blue = racer("blue", -30)

for i in range(25):
  red.forward(random.randint(1, 10))
  blue.forward(random.randint(1, 10))

turtle.done()