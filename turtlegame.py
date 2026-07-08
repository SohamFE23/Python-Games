from turtle import Turtle,Screen
import random

screen=Screen()
screen.setup(500,400)
colors=["red","blue","green","yellow","violet"]
user_bet= screen.textinput(title="Make your bet",prompt="Which Turtle will win")
y_positions=[-60,-30,0,30,60]
all_turtle=[]

for soham in range(0,5):
    tim=Turtle(shape="turtle")
    tim.color(colors[soham])
    tim.penup()
    tim.goto(-230,y_positions[soham])
    all_turtle.append(tim)

if user_bet:
    is_race_on=True

while is_race_on:

    for turtle in all_turtle:
        if turtle.xcor()>230:
            is_race_on=False
            winning_turtle=turtle.pencolor()
            if winning_turtle==user_bet:
                print(f"{user_bet} wins")
            else:
                print(f"{winning_turtle} won and {user_bet} lost")
        rand_distance=random.randint(0,5)
        turtle.forward(rand_distance)






screen.exitonclick()
