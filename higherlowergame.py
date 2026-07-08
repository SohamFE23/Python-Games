import random

hilow = [
    ("Amitabh Bacchan", "Big actor", "Bollywood", 199),
    ("Tony Stark", "Superhero", "Hollywood", 2000),
    ("Narendra Modi", "Prime Minister", "India", 10000),
    ("Eknath Shinde", "Politician", "Shivsena", 150)
]

p = 0

def soham():
    print("""
    _      _       _                 _                            
    | |   (_)     | |               | |                           
    | |__  _  __ _| |__   ___ _ __  | |     _____      _____ _ __ 
    | '_ \| |/ _` | '_ \ / _ \ '__| | |    / _ \ \ /\ / / _ \ '__|
    | | | | | (_| | | | |  __/ |    | |___| (_) \ V  V /  __/ |   
    |_| |_|_|\__, |_| |_|\___|_|    |______\___/ \_/\_/ \___|_|   
            __/ |                                               
            |___/                                                """)

    a = random.choice(hilow)
    b = random.choice(hilow)
    
    # Ensure a and b are not the same
    while a == b:
        b = random.choice(hilow)

    print(f"\nCompare A: {a[0]}, a {a[1]} from {a[2]}")
    print(f"Against B: {b[0]}, a {b[1]} from {b[2]}")
    
    p = input("Guess which of the following will have more fan following? Choose 'a' or 'b': ").lower()
    print(f"\nPopularity A: {a[3]}")
    print(f"Popularity B: {b[3]}")

    if p == "a":
        if a[3] > b[3]:
            print("You won")
        elif a[3] == b[3]:
            print("Match Tied")
        else:
            print("You lose")
            return False
    elif p == "b":
        if b[3] > a[3]:
            print("You won")
        elif a[3] == b[3]:
            print("Match Tied")
        else:
            print("You lose")
            return False
    else:
        print("Invalid input. Please choose only 'a' or 'b'.")
    
    return True

keep_playing = soham()

# Continue only if not lost
while keep_playing:
    cont = input('\nDo you want to continue further? (y/n): ').lower()
    if cont == 'y':
        keep_playing = soham()
    else:
        print('Thank You for Playing!')
        break
else:
    print('Game Over. Better luck next time!')

