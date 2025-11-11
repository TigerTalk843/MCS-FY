#Q1) Count Uppercase and Lowercase Letters

text = input("Enter a string: ")
upper = 0
lower = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)




#Q2) Solve Tic-Tac-Toe Problem (basic game)

board = [' ']*9

def print_board():
    print(board[0],'|',board[1],'|',board[2])
    print('--+--+--')
    print(board[3],'|',board[4],'|',board[5])
    print('--+--+--')
    print(board[6],'|',board[7],'|',board[8])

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
    board[move] = turn
    if check_win(turn):
        print_board()
        print(turn, "Wins!")
        break
    turn = 'O' if turn=='X' else 'X'
else:
    print("It's a draw!")
