import turtle
import time

t = turtle.Turtle()

# t.speed()
# t.hideturtle()
# t.write("Hello", font=("Arial", 24, "bold"), align="center")


t.speed(1)
t.color("Orange")
t.begin_fill()
t.circle(50)
t.end_fill()

t.penup()
t.goto(0, 50)
t.color("black")
t.write("Sun", font=("Arial", 24, "bold"), align="center")
t.clear()
t.write("Yes!", font=("Arial", 23, "bold"), align="center")
time.sleep(2)
t.clear()
t.write("No!", font=("Arial", 45, "bold"), align="center")
t.hideturtle()


turtle.done()