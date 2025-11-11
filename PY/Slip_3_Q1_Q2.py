#Q1) Remove Punctuations
punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
text = input("Enter text: ")
no_punct = ""
for ch in text:
    if ch not in punctuations:
        no_punct += ch
print(no_punct)

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Q2) DFS (Initial=2, Goal=7)
graph = {
    1:[2,3],
    2:[4,5],
    3:[6,7],
    4:[],
    5:[],
    6:[],
    7:[]
}
visited = []
def dfs(node, goal):
    if node not in visited:
        print(node,end=" ")
        visited.append(node)
        if node==goal:
            print("\nGoal Found!")
            return True
        for n in graph[node]:
            if dfs(n,goal):
                return True
    return False

dfs(2,7)
