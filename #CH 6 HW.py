#CH 6 HW
#Macy Robbins 09/21/2025

def main():
    print("Welcome to the quiz!")
    score=0
    print("Answer each question with a, b, or c!")
    answer1=input("Question 1: What is the largest organ in the human body?\n a.Lungs b.skin c.heart")
    if answer1.lower() == "b":
        print("Correct.")
        score=score + 1
    else:
        print("Incorrect")
    print("Your score is", score)
    answer2=input("Question 2: What is the capitol city of Poland?\n a.Warsaw b.Krakow c.Madrid")
    if answer2.lower() == "a":
        print("Correct")
        score=score+1
    else:
        print("Incorrect")
    print("Your score is", score)
    answer3=input("Question 3: What is the square root of 144?\n a.13 b.22 c.12")
    if answer3.lower() == "c":
        print("Correct.")
        score=score+1
    else:
        print("Incorrect")
    print("Your score is", score) 
    answer4=input("Question 4: Where did Albert Einstein live before moving to the united states?\n a.France b.Germany c.England")
    if answer4.lower() == "b":
        print("Correct.")
        score=score+1
    else:
        print("Incorrect")
    print("Your score is", score)
    answer5=input("Question 5: What is the only planet in the solar system to rotate clockwise on its axis?\n a.jupiter b.venus c.mars")
    if answer5.lower() == "b":
        print("Correct.")
        score=score+1
    else:
        print("Incorrect")
    print("Your score is", score) 
    if score == 5:
        print("Awesome! You rock!")
    elif score == 4 or score == 3:
        print("Not bad. Try again soon!")
    else:
        print("Better luck next time :(.")
   

main()

