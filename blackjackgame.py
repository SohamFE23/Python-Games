print("""  ____  _            _        _            _       _____                       
 |  _ \| |          | |      | |          | |     / ____|                      
 | |_) | | __ _  ___| | __   | | __ _  ___| | __ | |  __  __ _ _ __ ___   ___  
 |  _ <| |/ _` |/ __| |/ /   | |/ _` |/ __| |/ / | | |_ |/ _` | '_ ` _ \ / _ \ 
 | |_) | | (_| | (__|   < |__| | (_| | (__|   <  | |__| | (_| | | | | | |  __/ 
 |____/|_|\__,_|\___|_|\_\____/ \__,_|\___|_|\_\  \_____|\__,_|_| |_| |_|\___| 
                                                                               
                                                                               """)

def vedu():
    cards=[2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] # Assigning J,Q,K as 10

    def compare(u_score,c_score):
        if u_score == c_score:
            return "It's a Draw!"
        elif u_score == 0:
            return "User has Lost!"
        elif c_score == 0:
            return "Computer has Lost!"
        elif u_score > 21:
            return 'User has lost!'
        elif c_score > 21:
            return 'Computer has lost!'
        elif u_score > c_score:
            return "User has Won!"
        else:
            return "Computer has Won!"

    import random

    def deal_card():
        card=random.choice(cards)
        return card

    user_a=[]
    computer_a=[]
    user_score = -1    # Initialize user_score to -1 to ensure it is not 0 at start
    computer_score=-1  

    for _ in range(2):
        user_a.append(deal_card())
        computer_a.append(deal_card())

    print("Your Cards are:",user_a)
    print("Computer's first card is :",computer_a[0])   #As the Computer is distrubutor he will not show his second card

    is_game_over = False

    def scores(cards):
        if sum(cards)==21 and len(cards) == 2:
            return 21 
        
        if 11 in cards and sum(cards) > 21:
            cards.remove(11)
            cards.append(1)

        return sum(cards)

    while not is_game_over:
        print(user_a)
        user_score =scores(user_a)
        computer_score=scores(computer_a)
        print(f"Your score is {user_score}")

        if user_score > 21 or computer_score == 0 or user_score == 0:
            is_game_over = True
        else:
            user_deal=input("Type 'yes' to get another card and 'no' to stand and 'leave' to leave the game").lower()
            if user_deal == 'yes':
                user_a.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_a.append(deal_card())
        computer_score = scores(computer_a)

    print(f"Your final Computer's cards are {computer_a}")
    print(f"Computer's score is {computer_score}")

    print(compare(user_score,computer_score))


    replay=print("Do you want to play again?yes or no")
    while replay == "yes":
        user_a=[]
        computer_a=[]
        user_score = -1    # Initialize user_score to -1 to ensure it is not 0 at start
        computer_score=-1 

        for _ in range(2):
             user_a.append(deal_card())
             computer_a.append(deal_card())

        print("Your Cards are:",user_a)
        print("Computer's first card is :",computer_a[0])

        is_game_over = False

vedu()
replay = input('Do you want to play again. yes or no:').lower()
while replay == 'yes':
    vedu()
    replay= input("Do you want to play again? yes or no:").lower()

else:
    print("Thank you for playing the game!")


    
    

 










        


##def calculate_score(user_sum,computer_sum):
