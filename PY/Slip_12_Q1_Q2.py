#Q1) Calendar for Given Month and Year

import calendar
year = int(input("Enter year: "))
month = int(input("Enter month: "))
print(calendar.month(year, month))



#Q2) 4-Queens Problem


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

n = 4
board = [[0]*n for _ in range(n)]
solve(board, 0, n)
