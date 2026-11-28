def startGame():
    print("Welcome to NIM. You and the computer will alternate removing 1 or 2 sticks from the pile. Whoever draws the last stick wins.")
    sticks = 0
    while(sticks <= 0):
        sticks = input("How many sticks would you like to start with? Enter a positive integer.")
        try:
            sticks = int(sticks)
        except:
            print("Enter a positive integer.")
            sticks = 0

    print("The game will start with " + str(sticks) + " sticks.")
    startInput = 'x'
    while(startInput != 'y' and startInput != 'n'):
        startInput = input("Would you like to go first? Enter y or n.")
        #try:
        #    startInput = chr(startInput)
        #except:
        #    print("Enter y or n.")

    if(startInput == 'y'):
        start = 1
    else:
        start = 0

    #print("Starting game with " + str(sticks) + " sticks")
    if(start == 1):
        print("You will start.")
    if(start == 0):
        print("The computer will start.")
    nimTurn(sticks, start)

def nimTurn(sticks, playerTurn):
    if(sticks == 1): #the player whose turn it is will draw the last stick and win
        print("There is one stick left.")
        if(playerTurn == 1):
            print("You win! Congratulations.")
        if(playerTurn == 0):
            print("You lose! Try again.")
        return

    if(sticks == 0): #the last player to move, drew the last stick and won
        print("There are no sticks left.")
        if(playerTurn == 1):
            print("You lose! Try again.")
        if(playerTurn == 0):
            print("You win! Congratulations.")
        return
        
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
        if(sticks % 3 == 0):
            nimTurn(sticks - 1, 1)
        if(sticks % 3 == 1):
            nimTurn(sticks - 1, 1)
        if(sticks % 3 == 2):
            nimTurn(sticks - 2, 1)
            
if(__name__ == "__main__"):
    while(True):
        startGame()

        cont = 'x'
        while(cont != 'y' and cont != 'n'):
            cont = input("Would you like to play again? Enter y or n?")
            #try:
            #    cont = chr(cont)
            #except:
            #    print("Enter y or n.")
        if(cont == 'n'):
            break
    #print("end.")
            
