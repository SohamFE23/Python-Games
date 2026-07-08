#Used Turtle in the browser as Turtle graphics Python
import turtle
timmy = turtle.Turtle()
print(timmy)

my_screen = turtle.Screen()
timmy.shape("turtle")
timmy.color("pink")
timmy.forward(100)
print(my_screen.canvheight)
my_screen.exitonclick()


# from prettytable import PrettyTable
#
# table = PrettyTable()
# table.add_column("Pokemons",["Charizard","Pikachu"])
# table.add_column("Type",["Fire",'Electric'])
#
# print(table)
