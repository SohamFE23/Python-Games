# all about turtle module
from random import randint
from turtle import Turtle,Screen
import turtle as t
import heroes
import random
#https://cs111.wellesley.edu/labs/lab02/colors

timmy=Turtle()
timmy.shape("turtle")
timmy.pensize(4)
timmy.speed(10)  #can also be speed("fast/fastest/slow/slowest")

colors = ["red", "blue", "green", "yellow", "purple", "orange", "black", "pink", "cyan"]


def shape(num_side):
    angle=360/num_side
    for sides in range(num_side):
        timmy.forward(100)
        timmy.right(angle)


# for shape_side in range(3,11):
#     timmy.color(random.choice(colors))
#     shape(shape_side)

t.colormode(255)
direction=[0,90,190,270]

def rgb_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    rgb_color = (r,g,b)
    return rgb_color

# for _ in range(100):
#     timmy.color(rgb_color())
#     timmy.forward(20)
#     timmy.setheading(random.choice(direction))
timmy.speed("fastest")

timmy.circle(100)
for _ in range(100):
    timmy.color(rgb_color())
    current_heading=timmy.heading()
    timmy.setheading(current_heading+10)
    timmy.circle(100)


screen = t.Screen()
screen.exitonclick()

#triagle
# timmy.color("red")
# for triangle in range(2):
#     timmy.right(120)
#     timmy.forward(100)
# timmy.right(120)
#
# #square
# timmy.color("pink")
# for square in range(4):
#     timmy.forward(100)
#     timmy.right(90)
#
# #pentagon
# timmy.color("green")
# for pentagon in range(5):
#     timmy.forward(100)
#     timmy.right(72)
#
# timmy.color("blue")
# for hexagon in range(6):
#     timmy.forward(100)
#     timmy.right(60)




#dashed line
# for dash in range(5):
#     timmy.forward(10)
#     timmy.penup()
#     timmy.forward(10)
#     timmy.pendown()







