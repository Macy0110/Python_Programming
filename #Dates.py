#Dates.py
#Macy Robbins 10/05/2025

def main():
    date=input("Enter the date in the format of mm/dd/yyyy ")
    month_num=date[:2]
    day=date[3:5]
    year=date[6:]
    months=["January" , "February" , "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"] 
    month_name=months[int(month_num)-1]
    print("The date is", month_name, day + ",", year)

main()