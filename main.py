from colors import color_list
import turtle as t
from turtle import Screen
import random

# Colormode change so we can use rgb colors.
dotty = t.Turtle()
t.colormode(255)
dotty.speed("fastest")
dotty.hideturtle()


# Will make 1 row of 10 dots
def row():
    for _ in range(1, 10):
        dotty.dot(20, random.choice(color_list))
        dotty.penup()
        dotty.forward(50)
        dotty.pendown()
        dotty.dot(20)


# Used to set the first bottom left of center. Each new row will be 50 higher on the y axis.
# Painting will be a total of 100 dots 10x10 and centered in the window
def painting(x, y):
    for _ in range(10):
        dotty.penup()
        dotty.goto(x, y)
        dotty.pendown()
        row()
        y += 50


# x y values to start us off
painting(-250, -200)
screen = Screen()
screen.exitonclick()
