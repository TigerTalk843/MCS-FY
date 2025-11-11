#Q1) Lemmatization using NLTK

#Goal: Convert words to their root form (e.g. running → run).

import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# Download NLTK data (run once)
nltk.download('punkt')
nltk.download('wordnet')

text = "The cats are running faster than the dogs."
words = word_tokenize(text)

lemmatizer = WordNetLemmatizer()

print("Original Words:", words)
print("Lemmatized Words:")
for w in words:
    print(lemmatizer.lemmatize(w))


---------------------------------------------------------------------------------------------------------------------------

#Q2) Breadth First Search (BFS)

#Initial node = 1, Goal = 8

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
