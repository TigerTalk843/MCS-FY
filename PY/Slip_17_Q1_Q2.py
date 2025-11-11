#Q1) Hill Climbing Algorithm

import random

def f(x):
    return -x**2 + 4*x

def hill_climb():
    x = random.uniform(0,4)
    step = 0.01
    for i in range(1000):
        left, right = x-step, x+step
        if f(left) > f(x):
            x = left
        elif f(right) > f(x):
            x = right
        else:
            break
    return x, f(x)

best_x, best_y = hill_climb()
print("Best X:", best_x)
print("Max f(x):", best_y)



#Q2) A Algorithm (Start=A, Goal=G)*

from queue import PriorityQueue

graph = {
    'A': [('B',1),('C',3)],
    'B': [('D',1),('E',5)],
    'C': [('F',2)],
    'D': [],
    'E': [('G',1)],
    'F': [('G',5)],
    'G': []
}

heuristic = {'A':6,'B':5,'C':4,'D':3,'E':2,'F':1,'G':0}

def a_star(start, goal):
    pq = PriorityQueue()
    pq.put((0, start))
    g_cost = {start: 0}
    path = {start: None}

    while not pq.empty():
        _, current = pq.get()
        if current == goal:
            print("Goal Reached!")
            return path, g_cost
        for neighbor, cost in graph[current]:
            new_cost = g_cost[current] + cost
            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                f = new_cost + heuristic[neighbor]
                pq.put((f, neighbor))
                path[neighbor] = current

path, g = a_star('A','G')
print("Cost to each node:", g)
