# Slip 1
# Q1: Python program that demonstrates the Hill Climbing algorithm to find the maximum of a function
#
# Example: f(x) = -x^2 + 4x
#
# Step-by-Step Solution:
# Step 1: Define the mathematical function
# Step 2: Start from a random point x
# Step 3: Calculate small changes (neighbor) and find if moving gives a higher value
# Step 4: Stop when no improvement occurs

import random

# Step 1: Define the function
def f(x):
    return -x**2 + 4*x

# Step 2: Hill climbing function
def hill_climb():
    # Random start between 0 and 4
    current_x = random.uniform(0, 4)
    step_size = 0.01
    max_iterations = 1000

    for _ in range(max_iterations):
        # Try small positive and negative steps
        left_x = current_x - step_size
        right_x = current_x + step_size

        # Evaluate both neighbors
        current_value = f(current_x)
        left_value = f(left_x)
        right_value = f(right_x)

        # Move to the better neighbor
        if left_value > current_value:
            current_x = left_x
        elif right_value > current_value:
            current_x = right_x
        else:
            break  # No improvement -> stop

    return current_x, f(current_x)

# Step 3: Run the algorithm
best_x, best_y = hill_climb()
print("Best X:", best_x)
print("Maximum value f(x):", best_y)


#Q2: Depth First Search (DFS) Algorithm

#Initial Node = 1, Goal Node = 8

#✅ Step-by-Step Solution

#Step 1: Represent the graph using a dictionary (adjacency list).
#Step 2: Use recursion or a stack to traverse depth-first.
#Step 3: Stop when the goal node (8) is found.

# Step 1: Represent graph as adjacency list
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6],
    4: [],
    5: [7, 8],
    6: [],
    7: [],
    8: []
}

# Step 2: DFS using recursion
visited = []

def dfs(node, goal):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        if node == goal:
            print("\nGoal node found!")
            return True
        for neighbor in graph[node]:
            if dfs(neighbor, goal):
                return True
    return False

# Step 3: Start DFS
print("DFS Traversal:")
dfs(1, 8)
