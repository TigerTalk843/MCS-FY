#Q1) 8-Puzzle using A Algorithm (simplified version)*

from heapq import heappush, heappop

goal = [[1,2,3],
        [4,5,6],
        [7,8,0]]

moves = [(1,0),(-1,0),(0,1),(0,-1)]

def heuristic(state):
    # Manhattan distance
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


#Q2) Water Jug Problem (5 & 7 gallons → target 4)

def water_jug():
    visited = set()
    stack = [(0,0)]  # (x,y) -> (jug1, jug2)

    while stack:
        x,y = stack.pop()
        if (x,y) in visited:
            continue
        visited.add((x,y))
        print(x, y)

        if y == 4:
            print("Goal Reached!")
            return

        # Possible operations
        moves = [
            (5,y),      # Fill jug1
            (x,7),      # Fill jug2
            (0,y),      # Empty jug1
            (x,0),      # Empty jug2
            (x - min(x,7-y), y + min(x,7-y)), # Pour jug1->jug2
            (x + min(y,5-x), y - min(y,5-x))  # Pour jug2->jug1
        ]

        for m in moves:
            if m not in visited:
                stack.append(m)

water_jug()
