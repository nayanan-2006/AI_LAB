
def depth_limited_search(node, goal, graph, limit, path):
    if node == goal:
        return path + [node]

    if limit == 0:
        return "cutoff"

    cutoff_occurred = False

    for child in graph.get(node, []):
        if child not in path:
            result = depth_limited_search(
                child, goal, graph, limit - 1, path + [node]
            )

            if isinstance(result, list):
                return result

            if result == "cutoff":
                cutoff_occurred = True

    if cutoff_occurred:
        return "cutoff"

    return "failure"


def iterative_deepening_search(initial, goal, graph, maximum_depth):
    for depth in range(maximum_depth + 1):
        result = depth_limited_search(
            initial, goal, graph, depth, []
        )

        if isinstance(result, list):
            print("\nGoal found!")
            print("Solution path:", " -> ".join(result))
            print("Solution depth:", len(result) - 1)
            return

    print("\nGoal not found within the specified maximum depth.")


# User input
initial = input("Initial State: ").strip()
goal = input("Goal State: ").strip()
maximum_depth = int(input("Maximum Depth: "))

graph = {}

n = int(input("Number of nodes in the search tree: "))

print("Enter each node and its children separated by spaces.")
print("Enter - if the node has no children.")

for _ in range(n):
    node, *children = input().strip().split()

    if children == ['-']:
        children = []

    graph[node] = children

# Perform IDS
print("\n--- Iterative Deepening Search ---")
iterative_deepening_search(initial, goal, graph, maximum_depth)
