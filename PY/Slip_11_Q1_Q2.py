
#Q1) Means–End Analysis Algorithm

#Transform one string into another by substituting letters step-by-step.

start = "abc"
goal = "xyz"

while start != goal:
    print("Current:", start)
    new = ""
    for i in range(len(start)):
        if start[i] != goal[i]:
            new += goal[i]
        else:
            new += start[i]
    start = new
print("Goal reached:", start)


#Q2) Water Jug Problem (4 & 3 gallon → target 2)

def water_jug():
    visited = set()
    stack = [(0,0)]
    while stack:
        x,y = stack.pop()
        if (x,y) in visited:
            continue
        visited.add((x,y))
        print(x, y)
        if y == 2:
            print("Goal reached!")
            return
        moves = [
            (4,y),  # Fill jug1
            (x,3),  # Fill jug2
            (0,y),  # Empty jug1
            (x,0),  # Empty jug2
            (x - min(x,3-y), y + min(x,3-y)), # Pour jug1->jug2
            (x + min(y,4-x), y - min(y,4-x))  # Pour jug2->jug1
        ]
        for m in moves:
            if m not in visited:
                stack.append(m)

water_jug()
