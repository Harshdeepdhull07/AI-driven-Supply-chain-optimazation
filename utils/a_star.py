import heapq

# GRAPH
graph = {

    'Warehouse A': {
        'Hub 1': 4,
        'Hub 2': 2
    },

    'Warehouse B': {
        'Hub 1': 3,
        'Hub 3': 6
    },

    'Hub 1': {
        'Store X': 5,
        'Store Y': 7
    },

    'Hub 2': {
        'Store X': 3,
        'Store Z': 6
    },

    'Hub 3': {
        'Store Y': 2,
        'Store Z': 4
    },

    'Store X': {},
    'Store Y': {},
    'Store Z': {}
}

# HEURISTICS
heuristic = {

    'Warehouse A': 7,
    'Warehouse B': 6,

    'Hub 1': 4,
    'Hub 2': 3,
    'Hub 3': 2,

    'Store X': 0,
    'Store Y': 0,
    'Store Z': 0
}

# A* SEARCH
def a_star(start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (0, start)
    )

    came_from = {}

    cost_so_far = {}

    came_from[start] = None

    cost_so_far[start] = 0

    while priority_queue:

        current = heapq.heappop(
            priority_queue
        )[1]

        if current == goal:
            break

        for neighbor in graph[current]:

            new_cost = (
                cost_so_far[current]
                + graph[current][neighbor]
            )

            if (
                neighbor not in cost_so_far
                or new_cost < cost_so_far[neighbor]
            ):

                cost_so_far[neighbor] = new_cost

                priority = (
                    new_cost
                    + heuristic[neighbor]
                )

                heapq.heappush(
                    priority_queue,
                    (priority, neighbor)
                )

                came_from[neighbor] = current

    # RECONSTRUCT PATH
    path = []

    current = goal

    while current is not None:

        path.append(current)

        current = came_from.get(current)

    path.reverse()

    return path, cost_so_far.get(goal, 0)