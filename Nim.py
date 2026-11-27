def startGame(sticks, start):
    print("Starting game with " + str(sticks) + " sticks")
    if(start == 1):
        print("The player will start.")
    if(start == 0):
        print("The computer will start.")
    nimTurn(sticks, start)

def nimTurn(sticks, playerTurn):
    if(playerTurn == 1):
        print("Your turn, there are " + str(sticks) + " sticks.")
        taken = 0
        while(taken != 1 and taken != 2):
            #print((int(taken) == 1))
            #print("taken = " + str(taken))
            taken = input("How many sticks would you like to draw? Enter 1 or 2?")
            #print("You will take " + str(taken) + " sticks")
            try: 
                taken = int(taken)
            except: 
                print("Please enter an interger 1 or 2.")
        nimTurn(sticks - taken, 0) 
    if(playerTurn == 0): 
        print("It is the computer's turn. There are " + str(sticks) + " sticks.")

if(__name__ == "__main__"):
    startGame(5, 1)
