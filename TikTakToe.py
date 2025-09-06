import os
from os import system

Start = True

# all winning posible Here.......
Conditions = [
    [0,1,2],
    [3,4,5],
    [6,7,8],
    [0,4,8],
    [2,4,6],
    [0,3,6],
    [1,4,7],
    [2,5,8]
]

# Board
board = [" "," "," "," "," "," "," "," "," "]

# Introduction
def Intro():
    print("***************")
    print("* TIC TAC TOE *")
    print("***************")

# Body
def Body(board) :
    print("     |     |     ")
    print("  " + board[0] + "  |  " + board[1] + "  |  " + board[2] + "  ")
    print("_____|_____|_____")
    print("     |     |     ")
    print("  " + board[3] + "  |  " + board[4] + "  |  " + board[5] + "  ")
    print("_____|_____|_____")
    print("     |     |     ")
    print("  " + board[6] + "  |  " + board[7] + "  |  " + board[8] + "  ")
    print("     |     |     ")

# Player Switch..........................
def PlayerSwitch( player ) :
    return 'X' if player == 'O' else 'O'


#  check you are winner or not................
def CheckWinner(player) :
    for check in Conditions :
        if board[check[0]] == board[check[1]] == board[check[2]] == player:
            Body(board)
            print(f"Player {player} is the winner!")
            wait = input("Press Enter to continue...")
            return True
    return False         


#  main function to run
def Run() :
    player = 'X'
    Intro()
    turn = 0
    system('cls')

    while True:
        Body(board)
        prompt = f"Player {player}, enter your position (1-9): "
        position = int(input(prompt))

        if board[position - 1] == " ":
            board[position - 1] = player
            turn += 1
        else:
            print("That position is already taken! Try again.")
            continue

        if CheckWinner(player):
            Body(board)
            break
        elif turn == 9:
            print("It's a tie!")
            break
        Intro()
        player = PlayerSwitch(player)
        system('cls')



# Here call main function  
Run()
# after the complete the game then clear all 
system('cls')
