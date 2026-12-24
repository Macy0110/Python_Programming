#UserID.py
#Macy Robbins 10/05/2025

def main():
    print("This program will create a user ID based on your name!")
    first= input("Enter your first name ")
    last= input("Enter your last name ")
    first_part=first[0]
    last_part=last[:7]
    user_id=(first_part+last_part).lower()
    print("Your user ID is ", user_id)
main()
