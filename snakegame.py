from turtle import Turtle,Screen
import random
import time

screen=Screen()
screen.setup(600,500)
screen.bgcolor("black")
snake=Turtle()
screen.title('Snake Game')
screen.tracer(0)
segments=0

snake.shape="rectangle"
snake.color("white")
set_posx=[(-20,0),(0,0),(20,0)]
ved=[]

for new_segment in set_posx:
    segment=Turtle("square")
    segment.color("white")
    segment.penup()
    segment.goto(new_segment)
    ved.append(segment)


game_is_on=True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    for seg_num in range(len(ved)-1,0,-1):
        new_x=ved[seg_num-1].xcor()
        new_y = ved[seg_num - 1].ycor()
        ved[seg_num].goto(new_x,new_y)
    ved[0].forward(20)
    ved[0].left(90)



# def move_left():
#     ved.left(10)
#
# def move_right():
#     ved.right(10)
#
# def move_up():
#     ved.turn

screen.exitonclick()