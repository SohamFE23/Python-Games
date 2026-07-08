soham={
    "Coffee":["Espresso","Flappichino","Cappuchhino"] , "Water":[100,150,250] , "milk":[0,50,100] , "price": [180,230,320]
}

is_on=True

while is_on:

    option= input("Which coffee you like to order:")
    if option == "done":
        is_on = False
        print("Thank You for your order")
    # if option == "report":
    #     print("You have the quantity remained as _ ml of water, _ml of milk and _g of coffee powder")
    
    
    
        




#def report(soham,quantity,option):

    

def claude(option):
    if option in [0,1,2]:
        option=option-1
        print("You Ordered the ",soham["Coffee"][option])
        print("you used "+"ml of water",soham["Water"][option])
        print("You used ",soham["milk"][option])
        print("Your bill is ",soham["price"][option])

    # elif option is [3]:
    #     print("you used ",soham["Water"][option])
    #     print("You used ",soham["milk"][option])


    else:
        print("Thank You")

#claude(option)