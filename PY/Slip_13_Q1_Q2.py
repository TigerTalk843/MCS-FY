#Q1) Mini-Max Algorithm

import math

def minimax(depth, nodeIndex, isMax, scores, h):
    if depth == h:
        return scores[nodeIndex]
    if isMax:
        return max(minimax(depth+1, nodeIndex*2, False, scores, h),
                   minimax(depth+1, nodeIndex*2+1, False, scores, h))
    else:
        return min(minimax(depth+1, nodeIndex*2, True, scores, h),
                   minimax(depth+1, nodeIndex*2+1, True, scores, h))

scores = [3,5,6,9,1,2,0,-1]
h = math.log(len(scores),2)
print("Optimal value:", minimax(0,0,True,scores,int(h)))



#Q2) 8-Queens Problem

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

n = 8
board = [[0]*n for _ in range(n)]
solve(board, 0, n)
