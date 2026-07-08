##def meme(a,b):
    
##meme("a","b")

a=input("Enter the Name of Lover 1:").lower()
b=input("Enter the Name of Lover 2:").lower()
combine_string= a+b

t=combine_string.count("t")
r=combine_string.count("r")
u=combine_string.count("u")
e=combine_string.count("e")
true=t+r+u+e


l=combine_string.count("l")
o=combine_string.count("o")
v=combine_string.count("v")
e=combine_string.count("e") 
love=l+o+v+e
love_score= int(str(true)+str(love))
print(f"Your Love Score is {love_score}")

if(love_score > 20):
    print("You are Perfect for each other")
    
elif((love_score <=50 & love_score >=30)):
    print("Perfect Match")
else:
     print("Your Love score is Fake")
    