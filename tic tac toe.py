import random

board = [" "] * 9

def print_board():
    print(board[0], board[1], board[2])
    print(board[3], board[4], board[5])
    print(board[6], board[7], board[8])
    print()

def check_win(p):
    win_combos = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(board[a] == board[b] == board[c] == p for a,b,c in win_combos)

while True:
    print_board()
    move = int(input("Your move (0-8): "))
    if board[move] != " ":
        print("Invalid move!\n")
        continue

    board[move] = "X"

    if check_win("X"):
        print_board()
        print("You Win!")
        break
    if " " not in board:
        print_board()
        print("It's a Draw!")
        break

    ai = random.choice([i for i in range(9) if board[i] == " "])
    board[ai] = "O"
    print("AI played:", ai)

    if check_win("O"):
        print_board()
        print("AI Wins!")
        break
