#Energy Reqs.py 
#Macy Robbins 09/27/2025

def main():
    print("This program will take the average daily temperature and determine if it is a heating or cooling day.")
    cooling_days=0
    heating_days=0
    moredata="yes"
    while moredata=="yes":
        temp=float(input("What was the average temperature on that day?"))
        if temp > 80:
            cooling_days=cooling_days+(temp - 80)
            print("running total for cooling days:", cooling_days)
        elif temp < 60:
            heating_days=heating_days+(60 - temp)
            print("running total for heating days:", heating_days)
        moredata=input("Do you have another average temperatures to give? (yes to continue, enter to stop).")

    print("Total cooling day degrees was", cooling_days)
    print("Total heating day degrees was", heating_days)
    
main()
        
        

    
        
