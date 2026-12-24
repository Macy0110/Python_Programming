#CH 3 HW
#Macy Robbins 09/07/2025


import math
def main():
    #Below the user is prompted to enter two ordered pairs 
    (x1, y1)= eval(input("Enter an ordered pair x1, y1"))
    (x2, y2)= eval(input("Enter a second ordered pair x2, y2"))
    print("Your ordered pairs are", (x1,y1), "and", (x2, y2))
   #Below calculates the length of leg 1 and 2 of a right triangle 
    length_leg1= x2 - x1
    length_leg2= y2 - y1
    print("Length of leg 1 is", length_leg1)
    print("Length of leg 2 is", length_leg2)
    #Below calculates the distance between the points using pythagorean theorem 
    print("Use the pythagorean theorem to calculate the distance (hypotenuse) between the two points")
    hypotenuse= math.sqrt((x2-x1)**2 + (y2-y1)**2)
    hypotenuse= round(hypotenuse, 1)
    print("The hypotenuse is", hypotenuse)
    


main() 