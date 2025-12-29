l = ['Rock' , 'Paper' , 'Scissors']
x = ''
import random
from random import shuffle
from random import randint
while(x!="No"):
    shuffle(l)
    i = randint(0,2)
    a = l[i]
    b = input("Play your move(Rock,Paper,Scissors)")
    print("Player 1 picked {}".format(a))
    if(b=="Rock"):
         if(a=="Rock"):
             print("Invalid move!")
         elif(a=="Paper"):
            print("Paper beats Rock.You lose!")
         else:
            print("Rock beats Scissors. You win!")
    elif(b=="Paper"):
         if(a=="Rock"):
            print("Paper beats Rock. You win!")
         elif(a=="Paper"):
            print("Invalid move!")
         else:
            print("Scissors beats Paper. You lose!")
    elif(b=="Scissors"):
         if(a=="Rock"):
            print("Rock beats Scissors. You lose!")
         elif(a=="Paper"):
            print("Scissors beats Paper. You win!")
         else:
            print("Invalid Move!")
    else:
        print("Invalid Move!")
    x = input("Do you want to play again?(Yes/No)")
        
