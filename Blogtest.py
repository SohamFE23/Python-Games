from turtle import Turtle,Screen

tim = Turtle()
screen = Screen()

def move_forward():
    tim.forward(100)

def move_backward():
    tim.backward(100)

def move_clock():
    tim.circle(100)
    tim.left(90)

def move_anti():
    tim.circle(100)
    tim.right(90)

def move_left():
    tim.left(10)

def move_right():
    tim.right(10)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

def change_heading():
    current_heading= tim.heading()
    tim.setheading(current_heading+10)

screen.listen()
screen.onkey(key="v",fun =move_forward)
screen.onkey(key="e",fun =move_backward)
screen.onkey(key="d",fun =move_clock)
screen.onkey(key="a",fun =move_anti)
screen.onkey(key="s",fun =move_right)
screen.onkey(key="h",fun=move_left)
screen.onkey(key="r",fun=clear)
screen.onkey(key="i",fun=change_heading)

screen.exitonclick()