import heapq
from itertools import count


def a_star(graph, heuristic, start, goal):
    # Store (estimated total cost, tie-breaker, node, cost-so-far).
    if start not in graph :
        print("Start not in graph")
        return None, float("inf")
    if goal not in graph :
        print("Goal not in graph")
        return None, float("inf")
    open_queue = []
    tie_breaker = count()

    g_score = {start: 0}
    parent = {}

    heapq.heappush(
        open_queue,
        (heuristic[start], next(tie_breaker), start, 0),
    )

    while open_queue:
        _, _, current, current_g = heapq.heappop(open_queue)

        # Ignore outdated queue entries.
        if current_g != g_score[current]:
            continue

        if current == goal:
            path = []
            node = goal
            while node != start:
                path.append(node)
                node = parent[node]
            path.append(start)
            path.reverse()

            print("Path:", " -> ".join(path))
            print("Total cost:", g_score[goal])
            return path, g_score[goal]

        for neighbour, edge_cost in graph.get(current, {}).items():
            tentative_g = g_score[current] + edge_cost

            if tentative_g < g_score.get(neighbour, float("inf")):
                parent[neighbour] = current
                g_score[neighbour] = tentative_g
                f_score = tentative_g + heuristic[neighbour]

                heapq.heappush(
                    open_queue,
                    (f_score, next(tie_breaker), neighbour, tentative_g),
                )

    print("No path exists")
    return None, float("inf")


# Example: each edge maps to its cost.
graph = {
    "A": {"B": 1, "C": 2,"H":7},
    "B": {"D": 4, "E": 6},
    "C": {"F": 3, "G": 2},
    "D": {"E": 7},
    "E": {},
    "F": {"H": 1},
    "G": {"H": 2},
}
heuristic = {
    "A": 5,
    "B": 3,
    "C": 4,
    "D": 2,
    "E": 6,
    "F": 3,
    "G": 1,
    "H": 0,
}
s=input("Enter the start node: ")
g=input("Enter the goal node: ")
g1={
    'A':{'B':1},
    "B":{'A':2},
    "C":{}
}
h1={
    'A':2,
    'B':1,
    'C':0
}
a_star(g1, h1, s, g)