#Q1) Hangman Game

import random

words = ['apple', 'banana', 'cherry']
word = random.choice(words)
guesses = ''
turns = 5

while turns > 0:
    failed = 0
    for char in word:
        if char in guesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            failed += 1
    print()
    if failed == 0:
        print("You Win!")
        break

    guess = input("Guess a letter: ")
    guesses += guess

    if guess not in word:
        turns -= 1
        print("Wrong! You have", turns, "more guesses.")
        if turns == 0:
            print("You Lose! Word was:", word)

----------------------------------------------------------------------------------------------------------------------------------------------------------------

#Q2) Breadth First Search (BFS)

from collections import deque

graph = {
    1:[2,3],
    2:[4,5],
    3:[6,7,8],
    4:[],
    5:[],
    6:[],
    7:[],
    8:[]
}

def bfs(start, goal):
    visited = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.append(node)
            if node == goal:
                print("\nGoal Found!")
                return
            queue.extend(graph[node])

bfs(1,8)
