#Duplicates.py
# Macy Robbins 10/05/2025

def removeduplicates(somelist):
    new_list= []
    for item in somelist:
        if item not in new_list:
            new_list.append(item)
    return new_list
def main():
    original= ["cherries", "cherries", "strawberry", "lemon", "lime", "lemon"] 
    print("original list", original)
    no_duplicates= (removeduplicates(original))
    print("no duplication", no_duplicates) 
main()
    