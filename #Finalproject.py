#Finalproject.py 

def print_introduction(): #will be printed in main function to introduce players to the game 
    print("\nWelcome to Valorant rank guessing game.")
    print("\nIn this game you will answer a series of questions, and I will guess your rank!\n")
    print("Please follow the guidelines on how to answer each question.\n")
    print("Remember answers are based on ranked gameplay only except for the LAST question.\n")
    print("The last question is based on total hours played. This includes: Unrated, Swift, DM, TDM, etc.\n")
    print("Have fun :) !\n")

def headshot_precent_score(): # getting their headshot precentage and assigning it a score 
    print("\nPlease answer this question with a number rounded to the nearest 10th decimal point if you are able!\n") 
    while True: #loop through until they give a valid number 
        try: #exception handling for invalid numbers 
            precent=float(input("\nWhat is your headshot precentage rating?: ")) #Ask for HS precent 
            if precent <= 13.1: 
                return 1
            elif 13.2 <= precent <= 15.9: #If their HS precent is between _ and _ return correct amount of points
                return 2
            elif 16 <= precent <= 18.9:
                return 3
            elif 19 <= precent <= 21.3:
                return 4
            elif 21.4 <= precent <= 23.3:
                return 5
            elif 23.4 <= precent <= 25:
                return 6
            elif 25.1 <= precent <= 26.7:
                return 7
            elif 26.8 <= precent <= 29.9:
                return 8
            else: #anything above 29.9 is considered radiant so add 9 to score 
                return 9
        except ValueError:
            print("Sorry that is not a valid answer. Try again.")

def main_agent_score(): #getting their main agent and assigning it a score 
    #print list of agents so they know what is valid to type
    print("\nList of agents: Brimstone, Viper, Omen, Killjoy, Cypher, Sova, Sage, Phoenix, Jett,\n " 
    "Raze, Reyna, Breach, Sky, Yoru, Astra, KAY/O, Chamber, Neon, Fade, Harbor, Gekko, Deadlock, Iso,\n" 
    "Clove, Vyse, Tejo, Waylay, Veto\n")
    #make agent groups to simplify if statments 
    Group_1= ["brimstone", "phoenix", "harbor", "gekko"]
    Group_2= ["viper", "omen", "cypher", "sage", "raze", "reyna", "breach", "yoru", "astra", "kay/o", "chamber", "neon", "deadlock", "iso", "clove", "vyse", "tejo", "veto"]
    Group_3=["jett" , "sova", "fade", "killjoy", "skye", "waylay"]
    main_agent=input("What agent do you mainly play?: ").lower() 
    
    if main_agent == Group_1: # if they are in group 1 add 1 to score 
        return 2
    elif main_agent == Group_2: # if they are in group 2 add 2 to score 
        return 3
    elif main_agent == Group_3: # if they are in group 3 add 3 to score 
        return 4
    else:       #if they don't pick a valid option add nothing to their score 
        print("Sorry that is not an agent option. Nothing will be added to your score:(")                
        return 0
        

def playstyle_score(): #getting their playstyle and assigning it with a score 
    print("\nFor this question I will ask your playstyle!\n")
    print("\nPlease input one of these answers: solo, duo, or stack.\n")
    playstyle=input("\nPlease provide your playstyle: ").lower()
    
    if playstyle == "solo":
        return 1
    if playstyle == "duo":
        return 3 
    if playstyle == "stack":
        return 2
    else:
        print("That is not a playstyle option. Your score will not change.")
        return 0
        

def hours_played_score(): #getting the amount of hours they've played the game and assigning it a score 
    print("\nFor this question please only use whole numbers!\n")
    print("\nREMEMBER!! This question is based on all gameplay including ranked, unrated, DM, etc.\n") #reminder of rules 
    while True: #loop through until they give a valid number
        try: #exception handling for invalid answers 
            hours_played=int(input("\nHow many total hours do you have on Valorant?: ")) #integer because float isn't necessary for hour amount
            if hours_played <= 300: #If hours 300 or below add 1 and etc........
                return 0
            elif 301 <= hours_played <= 600: 
                return 1
            elif 601 <= hours_played <= 900: 
                return 2
            elif 901<= hours_played <= 1200: 
                return 3
            elif 1201 <= hours_played <= 1800: 
                return 4
            elif 1801 <= hours_played <= 2500:
                return 5
            else:
                return 6 #anything above 1800 add 6 to score 
        except ValueError:
            print("\nThis is not a valid number for hours played. Please try again!\n") #Let's them try again if they input an invalid num

def get_rank(total_score): #Using total points from questions above to calculate final score 
    if total_score <= 4: #converting final scores into the actual rank and returning that rank 
        return "Iron"
    elif 5 <= total_score <= 6:
        return "Bronze"
    elif 7 <= total_score <= 8:
        return "Silver"
    elif 9 <= total_score <= 10: 
        return "Gold"
    elif 11 <= total_score <= 12:
        return "Platinum"
    elif 13 <= total_score <= 14:
        return "Diamond"
    elif 15 <= total_score <= 16:
        return "Ascendent"
    elif 17 <= total_score <= 18:
        return "Immortal"
    else:
        return "Radiant"
    
    #MAIN FUNCTION
def main():
    print_introduction()
    while True: #PROGRAM WIDE LOOP 
        score=0 #start score at 0
        score+=headshot_precent_score() #get score from each function  
        score+=main_agent_score()
        score+=playstyle_score()
        score+=hours_played_score() 
        rank=get_rank(score) #take final score from all functions and return rank from get_rank

        print(f"\nBased on the answers you gave, I think your rank is {rank}") #print their rank based on their answers 
        replay=input("Would you like to play agin?: yes/no ") #loop program again if they want to play again 
        if replay != "yes": #if answer not equal to yes then break the loop 
            print("Thanks for playing! See you next time.")
            break #STOP LOOP

main()



    
    

    

   





    







