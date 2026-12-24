#Lab_5_Wages_Calculation.py
#Macy Robbins 09/17/2025

def main():
    print("This program calculates total wages for the week")
    hours=int(input("How many hours worked per week?"))
    hourly_rate=int(input("What is the hourly rate?"))
    if hours <= 40.0:
        print("The total wages are", hours * hourly_rate)
    else:
        print("The total wages are", (40 * hourly_rate) + ((hours - 40) * 1.5 * hourly_rate))


main()
   
