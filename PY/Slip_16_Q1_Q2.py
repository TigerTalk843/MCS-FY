#Q1) Tower of Hanoi

#Concept: Move all disks from source → destination using an auxiliary rod.

def tower_of_hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n-1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n-1, auxiliary, target, source)

n = int(input("Enter number of disks: "))
tower_of_hanoi(n, 'A', 'C', 'B')



#Q2) Tic-Tac-Toe Problem

board = [' ']*9

def print_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def check_win(sym):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a]==board[b]==board[c]==sym:
            return True
    return False

turn = 'X'
for i in range(9):
    print_board()
    move = int(input(f"Player {turn}, enter position (0-8): "))
    if board[move] == ' ':
        board[move] = turn
    else:
        print("Invalid move! Try again.")
        continue
    if check_win(turn):
        print_board()
        print(turn, "wins!")
        break
    turn = 'O' if turn == 'X' else 'X'
else:
    print("It's a draw!")
