#🧾 SLIP 2
#Q1) Calendar for given month and year

import calendar

year = int(input("Enter year: "))
month = int(input("Enter month: "))

print(calendar.month(year, month))

-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Q2) Depth First Search (DFS)
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [],
    5: [],
    6: [],
    7: []
}

visited = []

def dfs(node, goal):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        if node == goal:
            print("\nGoal Found!")
            return True
        for n in graph[node]:
            if dfs(n, goal):
                return True
    return False

dfs(1, 7)
