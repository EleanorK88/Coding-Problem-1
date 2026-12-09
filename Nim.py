import random

results = [["Sticks", "First Turn", "Winner"]]; #track overall results
currentGame = []; #track current game 

'''
    Starts the game of NIM
    No paramaters, user input is used 
    No return values
'''
def startGame():
    print("Welcome to NIM. You and the computer will alternate removing 1 or 2 sticks from the pile. Whoever draws the last stick wins.")
    sticks = 0
    while(sticks <= 0): #get user input for number of sticks
        sticks = input("How many sticks would you like to start with? Enter a positive integer.")
        try: #input validation
            sticks = int(sticks)
        except:
            print("Enter a positive integer.")
            sticks = 0

    global currentGame
    currentGame.append(sticks)

    print("The game will start with " + str(sticks) + " sticks.")
    startInput = 'x' 
    while(startInput != 'y' and startInput != 'n'): #get user input for who goes first
        startInput = input("Would you like to go first? Enter y or n.")

    if(startInput == 'y'): #convert y/n to 1/0 
        start = 1
        currentGame.append("Player")
        print("You will start.")
    else:
        start = 0
        currentGame.append("Computer")
        print("The computer will start.")
        

    nimTurn(sticks, start) #first game method call

'''
    Recursive method to play NIM. Each method call represents on turn. 
    Paramters: sticks - the number of sticks currently on the pile
        playerTurn - 1 if it is the players turn, 0 if it is the computer's turn
    No return values, results are printed to the terminal
'''
def nimTurn(sticks, playerTurn):
    global currentGame
    global results
    
    if(sticks == 1): #the player whose turn it is will draw the last stick and win
        print("There is one stick left.")
        if(playerTurn == 1):
            print("You win! Congratulations.")
            currentGame.append("Player")
        if(playerTurn == 0):
            print("You lose! Try again.")
            currentGame.append("Computer")

        results.append(currentGame) #add result of this game to results
        currentGame = [] #clear game tracker for next game
        return #exit method

    if(sticks == 0): #the last player to move, drew the last stick and won
        print("There are no sticks left.")
        if(playerTurn == 1):
            print("You lose! Try again.")
            currentGame.append("Computer")
        if(playerTurn == 0):
            print("You win! Congratulations.")
            currentGame.append("Player")

        results.append(currentGame) #add result of this game to results 
        currentGame = [] #clear game tracker for next game
        return #exit method
        
    if(playerTurn == 1): #player turn
        print("Your turn, there are " + str(sticks) + " sticks.")
        taken = 0
        while(taken != 1 and taken != 2): #get player input, keep trying until it is valid
            taken = input("How many sticks would you like to draw? Enter 1 or 2?")
            try: 
                taken = int(taken)
            except: 
                print("Please enter an interger 1 or 2.")
        nimTurn(sticks - taken, 0) #recursive call

    if(playerTurn == 0): #computer turn
        print("It is the computer's turn. There are " + str(sticks) + " sticks.")
        if(sticks % 3 == 0): #the computer can't win
            if(sticks == 3): #don't take 2 sticks if there are only three left 
                taken = 1
            else: #otherwise, randomly take one or 2
                taken = random.randint(1,2) 
        if(sticks % 3 == 1): #take one stick so player has a multiple of three
            taken = 1
        if(sticks % 3 == 2): #take two sticks so player has a multiple of three
            taken = 2

        print("The computer took " + str(taken) + " stick(s).")
        nimTurn(sticks - taken, 1) #recursive call
            
if(__name__ == "__main__"):
    while(True): #play games until 'n' input 
        startGame()

        cont = 'x'
        while(cont != 'y' and cont != 'n'):
            cont = input("Would you like to play again? Enter y or n?")
        if(cont == 'n'):
            break   

    print("Results:")
    print(*results, sep="\n") #print results, formatted with each game on it's own line