#Q1) Tic-Tac-Toe using Alpha-Beta Pruning (simplified)

#We’ll simulate AI choosing best moves.

import math

# Evaluate the board (simple scoring)
def evaluate(board):
    # Winning combinations
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a]==board[b]==board[c]:
            if board[a]=='X':
                return 1
            elif board[a]=='O':
                return -1
    return 0

# Alpha-Beta Minimax
def minimax(board, depth, alpha, beta, isMax):
    score = evaluate(board)
    if score != 0 or ' ' not in board:
        return score

    if isMax:
        best = -math.inf
        for i in range(9):
            if board[i]==' ':
                board[i]='X'
                best = max(best, minimax(board, depth+1, alpha, beta, False))
                board[i]=' '
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i]==' ':
                board[i]='O'
                best = min(best, minimax(board, depth+1, alpha, beta, True))
                board[i]=' '
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best

# Demo
board = ['X','O','X',
         'O','X',' ',
         ' ',' ','O']

print("Score:", minimax(board, 0, -math.inf, math.inf, True))



#Q2) Simple Chatbot

def chatbot():
    print("Hello! I'm your chatbot. Type 'bye' to exit.")
    while True:
        user = input("You: ").lower()
        if 'name' in user:
            print("Bot: I'm a simple chatbot made in Python.")
        elif 'college' in user:
            print("Bot: I study at JSPM's Rajarshi Shahu College of Engineering.")
        elif 'bye' in user:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I didn’t understand that.")

chatbot()
