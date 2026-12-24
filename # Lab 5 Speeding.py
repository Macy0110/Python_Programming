# Lab 5 Speeding.py
# Macy Robbins 09/17/2025

def main():
    print("This program will tell if you're speeding and write you a ticket.")
    speed_limit=int(input("What is the speed limi?"))
    speed=int(input("What is your clocked speed of mph?"))
    if speed <= speed_limit:
        print("You are not speeding")
    else:
        fine= 50 + (speed-speed_limit) * 5 
        if speed> 90:
            fine= 250 + (speed-speed_limit) * 5
        print("Your fine is", fine)
    
    

main()
