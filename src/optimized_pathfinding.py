import numpy as np
from numba import njit


@njit
def astar_numba(grid, start_x, start_y, goal_x, goal_y):

    height, width = grid.shape
    total = height * width

    costs = np.full(total, 1_000_000, dtype=np.int32)
    visited = np.zeros(total, dtype=np.bool_)

    parent = np.full(total, -1, dtype=np.int32)

    start = start_y * width + start_x
    goal = goal_y * width + goal_x

    costs[start] = 0

    open_list = np.empty(total, dtype=np.int32)
    open_count = 1
    open_list[0] = start

    directions = np.array([
        [0, 1],
        [0, -1],
        [1, 0],
        [-1, 0]
    ])

    while open_count > 0:

        # Find node with lowest estimated cost
        best_index = 0
        best_score = 1_000_000

        for i in range(open_count):
            node = open_list[i]

            x = node % width
            y = node // width

            h = abs(x - goal_x) + abs(y - goal_y)
            score = costs[node] + h

            if score < best_score:
                best_score = score
                best_index = i

        current = open_list[best_index]

        # Remove selected node
        open_count -= 1
        open_list[best_index] = open_list[open_count]

        if current == goal:
            break

        if visited[current]:
            continue

        visited[current] = True

        x = current % width
        y = current // width

        for i in range(4):

            nx = x + directions[i, 0]
            ny = y + directions[i, 1]

            if nx < 0 or nx >= width or ny < 0 or ny >= height:
                continue

            if grid[ny, nx] == 1:
                continue

            neighbor = ny * width + nx

            if visited[neighbor]:
                continue

            new_cost = costs[current] + 1

            if new_cost < costs[neighbor]:

                costs[neighbor] = new_cost
                parent[neighbor] = current

                # Add to open list if not already present
                found = False

                for j in range(open_count):
                    if open_list[j] == neighbor:
                        found = True
                        break

                if not found:
                    open_list[open_count] = neighbor
                    open_count += 1

    if costs[goal] == 1_000_000:
        return np.empty((0, 2), dtype=np.int32)

    # Reconstruct path
    path = np.empty((total, 2), dtype=np.int32)

    current = goal
    count = 0

    while current != -1:

        path[count, 0] = current % width
        path[count, 1] = current // width

        count += 1

        if current == start:
            break

        current = parent[current]

    # Reverse path so it starts at the source
    result = np.empty((count, 2), dtype=np.int32)

    for i in range(count):
        result[i] = path[count - 1 - i]

    return result


if __name__ == "__main__":

    grid = np.zeros((10, 10), dtype=np.int32)

    obstacles = [
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4), (6, 4), (6, 5)
    ]

    for x, y in obstacles:
        grid[y, x] = 1

    path = astar_numba(grid, 0, 0, 8, 8)

    print("\n===== NUMBA OPTIMIZED A* =====")

    print("Start: (0, 0)")
    print("Destination: (8, 8)")
    print("Path:", path.tolist())
    print("Total movements:", len(path) - 1)

    print("\nNumba A* completed successfully!")
