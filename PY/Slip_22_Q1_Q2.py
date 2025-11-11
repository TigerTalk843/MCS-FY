#Q1) Alpha-Beta Pruning

import math

def alphabeta(depth, node, isMax, values, alpha, beta, h):
    if depth == h:
        return values[node]

    if isMax:
        best = -math.inf
        for i in range(2):
            val = alphabeta(depth+1, node*2+i, False, values, alpha, beta, h)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = math.inf
        for i in range(2):
            val = alphabeta(depth+1, node*2+i, True, values, alpha, beta, h)
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best

values = [3,5,6,9,1,2,0,-1]
h = math.log(len(values),2)
print("Optimal value:", alphabeta(0,0,True,values,-math.inf,math.inf,int(h)))



#Q2) Simple Chatbot

def chatbot():
    print("Hello! I'm a chatbot. Type 'bye' to exit.")
    while True:
        msg = input("You: ").lower()
        if 'name' in msg:
            print("Bot: I'm your college chatbot.")
        elif 'college' in msg:
            print("Bot: JSPM's Rajarshi Shahu College of Engineering.")
        elif 'help' in msg:
            print("Bot: I can tell you about the college, courses, or teachers.")
        elif 'bye' in msg:
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I didn’t understand that.")

chatbot()
