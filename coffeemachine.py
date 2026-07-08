#Espresso - rs.150/50 ml water/ 18g coffee
#Latte - rs.210/200ml water/24g coffee/150ml milk
#Cappuccino - rs 320/ 250ml water / 24g coffee/100ml milk
# Coffee machine capacity is 300ml of water, 200ml of milk and 100g of coffee powder
ad={
    "Espresso":150,
    "Latte":210,
    "Cappuccino":320
}
user=input("Welcome Sir What you like to order('1' for espresso)('2' for latte)('3' for Cappucinno):")
water=300
coffeepowder=100
milk=200


coffee_usage={
"Espresso":50,
"Latte":200,
"Cappuccino":250
}

print()
# ingredients=(
#     50,200,250
# )
# def make_coffee(choice):
#     for choice in list:
#     if choice not in list:
#         print('Invalid')
#     if list[choice] >= coffee_usage[choice]:
#         list[choice] -= coffee_usage[choice]
#         print(f"{choice} made. Remaining: {coffee_stock[choice]} ml")
#     else:
#         print(f"⚠️ {choice} is out of stock!")


# make_coffee("Latte")
from menu import Menu,MenuItem
