#Q1) College Information Bot

def college_bot():
    print("Hello! I'm your college info bot. Type 'exit' to quit.")
    while True:
        msg = input("You: ").lower()
        if 'name' in msg:
            print("Bot: JSPM's Rajarshi Shahu College of Engineering.")
        elif 'address' in msg:
            print("Bot: Tathawade, Pune, Maharashtra, India.")
        elif 'course' in msg:
            print("Bot: B.Tech, M.Tech, MBA, MCA courses are offered.")
        elif 'exit' in msg:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don’t know that.")

college_bot()


#Q2) Mini-Max Algorithm

import math

def minimax(depth, node, isMax, values, height):
    if depth == height:
        return values[node]
    if isMax:
        return max(minimax(depth+1, node*2, False, values, height),
                   minimax(depth+1, node*2+1, False, values, height))
    else:
        return min(minimax(depth+1, node*2, True, values, height),
                   minimax(depth+1, node*2+1, True, values, height))

values = [3,5,6,9,1,2,0,-1]
height = math.log(len(values),2)
print("Optimal value:", minimax(0,0,True,values,int(height)))
