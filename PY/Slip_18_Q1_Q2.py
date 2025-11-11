#Q1) Remove Stop Words (from text file)

#Create a text file data.txt with some text, then run:

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('stopwords')

file = open("data.txt","r")
text = file.read()
file.close()

words = word_tokenize(text)
filtered = [w for w in words if w.lower() not in stopwords.words('english')]

print("Original:", words)
print("Filtered:", filtered)


#Q2) A Algorithm for Object Arrangement (Example Simplified)*

#We’ll simulate arranging objects by heuristic (smaller remaining space = better fit).

import heapq

objects = [('rect',4),('square',3),('rect',2),('square',1)]
room_size = 10

def heuristic(used):
    return room_size - used  # remaining space

def arrange():
    used = 0
    pq = []
    for shape, size in objects:
        used += size
        heapq.heappush(pq, (heuristic(used), shape))
    while pq:
        h, s = heapq.heappop(pq)
        print(f"Placed {s}, remaining space: {h}")

arrange()

