
a=input("Enter the name of bidder1:").lower()
price_a=int(input('Enter the bidding amount:-'))
b=input("Enter the bid player name 2:").lower()
price_b=int(input('Enter the bidding amount:-'))
c=input("Enter the bid player name 3:").lower()
price_c=int(input('Enter the bidding amount:-'))

bid={
    a:price_a,
    b:price_b,
    c:price_c

}    

highest_bidder= ":"
highest_bidder=max(bid,key=bid.get)
highest_amount=bid[highest_bidder]

print("the highest bidder is :",highest_bidder.capitalize())
