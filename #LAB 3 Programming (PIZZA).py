#LAB 3 Programming 
#Macy Robbins 9/04/2025


#This program calculates the cost per square inch of a circular pizza given its diameter and price

import math 
def main():
    print("This program calculates the cost per square inch of a circular pizza")
    diameter= float(input("Enter the diameter of a pizza in inches:"))
    price= float(input("Enter the price of a pizza:"))
    radius= diameter/2 
    area= math.pi * (radius ** 2)
    cost = price/area
    print("The cost per square inch of your pizza is: $" , round(cost, 3))

main()

