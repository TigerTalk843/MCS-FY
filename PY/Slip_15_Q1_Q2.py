#Q1) Monkey Banana Problem

def monkey_banana():
    state = {'monkey':'floor', 'box':'corner', 'banana':'ceiling'}
    print("Initial:", state)

    # Move box under banana
    state['box'] = 'under banana'
    print("Monkey moves box under banana")

    # Monkey climbs box
    state['monkey'] = 'on box'
    print("Monkey climbs on box")

    # Monkey gets banana
    state['banana'] = 'with monkey'
    print("Monkey picks banana")

    print("Goal achieved:", state)

monkey_banana()


#Q2) Iterative Deepening DFS (Goal = G)

graph = {
    'A':['B','C'],
    'B':['D','E'],
    'C':['F','G'],
    'D':[],
    'E':[],
    'F':[],
    'G':[]
}

def dls(node, goal, depth):
    if depth == 0 and node == goal:
        return True
    if depth > 0:
        for child in graph[node]:
            if dls(child, goal, depth-1):
                return True
    return False

def iddfs(start, goal, max_depth):
    for depth in range(max_depth+1):
        if dls(start, goal, depth):
            print("Goal found at depth", depth)
            return
    print("Goal not found.")

iddfs('A','G',3)
