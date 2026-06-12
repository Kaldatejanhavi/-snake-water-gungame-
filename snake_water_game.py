'''
1 for snake
-1  for water
0 for gun
'''
import random


computer = random.choice([1, -1, 0])
youstr = input("Enter your choice : ")
youDict = {"snake": 1, "water": -1, "gun": 0}
you = youDict[youstr]
reverseDict = {1: "snake", -1: "water", 0: "gun"}

# by now we have computer and you both in number form
print(f"computer choose {reverseDict[computer]}")

if(computer == you):
    print("Draw")
else:
    if(computer == 1 and you == -1):
        print("Computer wins" )

    elif(computer == -1 and you == 0): 
        print("Computer wins" ) 
    elif(computer == 0 and you == -1): 
        print("Computer wins" ) 
    elif(computer == -1 and you == 1):  
        print("You win" )
    elif(computer == 1 and you == -1):  
        print("You win" )
    elif(computer == 1 and you == 0):   
         print("You win" )
    elif(computer == 0 and you == 1):   
         print("You win" )
    else:       
        print("something wrong")
