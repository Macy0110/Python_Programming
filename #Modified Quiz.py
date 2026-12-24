#Modified Quiz.py
#Macy Robbins 09/28/2025


def ask_question(prompt, correct_answer):
    while True:
        answer=input(prompt).lower()
        if answer == correct_answer:
            print("Correct!")
            return
        elif answer == "skip":
            print("The correct answer is", correct_answer)
            return
        else:
            print("Sorry, try again!")
def quiz():
    ask_question("Question 1: What is the largest organ in the human body?\n a.Lungs b.skin c.heart" , "b")

    ask_question("Question 2: What is the capital city of Poland?\n a.Warsaw b.Krakow c.Madrid" , "a")

    ask_question("Question 3: What is the square root of 144?\n a.13 b.22 c.12" , "c")

    ask_question("Question 4: Where did Albert Einstein live before moving to the united states?\n a.France b.Germany c.England" , "b")

    ask_question("Question 5: What is the only planet in the solar system to rotate clockwise on its axis?\n a.jupiter b.venus c.mars" , "b")
   
def main():
    print("Welcome to the quiz!")
    while True:
        quiz()
        play_again=input("Would you like to play again? yes or no.")
        if play_again != "yes":
            print("Thank you for playing!")
            break
main()
