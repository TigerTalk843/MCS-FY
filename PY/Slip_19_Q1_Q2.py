#Q1) Hangman Game

import random

words = ['apple','banana','cherry']
word = random.choice(words)
guessed = ''
turns = 6

while turns > 0:
    failed = 0
    for ch in word:
        if ch in guessed:
            print(ch, end=' ')
        else:
            print('_', end=' ')
            failed += 1
    print()
    if failed == 0:
        print("You Win!")
        break
    guess = input("Guess a letter: ")
    guessed += guess
    if guess not in word:
        turns -= 1
        print("Wrong! Attempts left:", turns)
        if turns == 0:
            print("You Lose! The word was:", word)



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