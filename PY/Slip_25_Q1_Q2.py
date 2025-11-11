#Q1) College Information Bot

def college_bot():
    print("Hello! I'm your college info bot. Type 'exit' to quit.")
    while True:
        msg = input("You: ").lower()
        if 'college' in msg:
            print("Bot: JSPM's Rajarshi Shahu College of Engineering, Tathawade.")
        elif 'courses' in msg:
            print("Bot: Courses offered: B.Tech, M.Tech, MBA, MCA.")
        elif 'principal' in msg:
            print("Bot: Dr. Pravin Londhe is the Principal.")
        elif 'exit' in msg:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

college_bot()




#Q2) 8-Puzzle Problem

from heapq import heappush, heappop

goal = [[1,2,3],[4,5,6],[7,8,0]]

moves = [(1,0),(-1,0),(0,1),(0,-1)]

def heuristic(state):
    dist = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                x, y = divmod(val-1, 3)
                dist += abs(x-i) + abs(y-j)
    return dist

def get_neighbors(state):
    for i in range(3):
        for j in range(3):
            if state[i][j]==0:
                x,y=i,j
    for dx,dy in moves:
        nx,ny=x+dx,y+dy
        if 0<=nx<3 and 0<=ny<3:
            new=[row[:] for row in state]
            new[x][y],new[nx][ny]=new[nx][ny],new[x][y]
            yield new

def astar(start):
    pq=[]
    heappush(pq,(heuristic(start),start))
    visited=set()
    while pq:
        _,state=heappop(pq)
        if state==goal:
            print("Goal Reached!")
            return
        visited.add(str(state))
        for nxt in get_neighbors(state):
            if str(nxt) not in visited:
                heappush(pq,(heuristic(nxt),nxt))

start = [[1,2,3],[4,0,6],[7,5,8]]
astar(start)