#Q1) Remove Stop Words using NLTK

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('stopwords')

text = "This is a simple example showing how to remove stop words from text."
words = word_tokenize(text)

filtered = [w for w in words if w.lower() not in stopwords.words('english')]

print("Original:", words)
print("Without Stopwords:", filtered)


#Q2) Breadth First Search (BFS)

#Initial = 1, Goal = 8

#(Same BFS program as Slip 5.)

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
                print("\nGoal Node Found!")
                return
            queue.extend(graph[node])

bfs(1,8)
