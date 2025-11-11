#Q1) Sort Sentence in Alphabetical Order

sentence = input("Enter a sentence: ")
words = sentence.split()
words.sort()
print("Alphabetical order:", " ".join(words))



#Q2) n-Queens Problem (generalized)

def print_board(board):
    for row in board:
        print(" ".join('Q' if x else '.' for x in row))
    print()

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i][col]: return False
        if col - (row - i) >= 0 and board[i][col - (row - i)]: return False
        if col + (row - i) < n and board[i][col + (row - i)]: return False
    return True

def solve(board, row, n):
    if row == n:
        print_board(board)
        return True
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            solve(board, row + 1, n)
            board[row][col] = 0

n = int(input("Enter N for N-Queens: "))
board = [[0]*n for _ in range(n)]
solve(board, 0, n)
