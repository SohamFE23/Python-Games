class Admin:
    def __init__(self,q_text,q_answer):
        self.text = q_text
        self.answer = q_answer

    def user(self,q_answer):
        self.answer = p_answer
        print(self.answer)


newquestion1 = Admin("MS dhoni retired from ipl","false")
newquestion2 = Admin("Is Rohit Sharma retired from test","true")
newquestion3 = Admin("Is Instagram addictive","true")

newquestion = [newquestion1, newquestion2]
newquestion.append(newquestion3)
for question in newquestion:
    score=0
    print(question.text)
    p_answer = input("True or False:").lower()

    if question.answer.lower() != p_answer:
        print("Sorry, the answer is wrong.")
    else:
        print("Your answer is correct.")
        score +=1

    print("Your score is:",score)





# if newquestion.answer  != p_answer:
#     print("sorry,the answer is wrong")
# else:
#     print("Your answer is correct")
# newquestion.user(newquestion.answer)



