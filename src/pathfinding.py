import heapq


class WarehouseGrid:
    def __init__(self, width, height, obstacles=None):
        self.width = width
        self.height = height
        self.obstacles = obstacles or set()

    def is_valid(self, position):
        x, y = position

        return (
            0 <= x < self.width
            and 0 <= y < self.height
            and position not in self.obstacles
        )

    def get_neighbors(self, position):
        x, y = position

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        neighbors = []

        for dx, dy in directions:
            next_position = (x + dx, y + dy)

            if self.is_valid(next_position):
                neighbors.append(next_position)

        return neighbors


def heuristic(a, b):
    # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid, start, goal):
    priority_queue = []

    heapq.heappush(priority_queue, (0, start))

    came_from = {}

    cost_so_far = {
        start: 0
    }

    while priority_queue:

        _, current = heapq.heappop(priority_queue)

        if current == goal:
            path = [current]

            while current in came_from:
                current = came_from[current]
                path.append(current)

            path.reverse()
            return path

        for neighbor in grid.get_neighbors(current):

            new_cost = cost_so_far[current] + 1

            if (
                neighbor not in cost_so_far
                or new_cost < cost_so_far[neighbor]
            ):

                cost_so_far[neighbor] = new_cost

                priority = (
                    new_cost + heuristic(neighbor, goal)
                )

                heapq.heappush(
                    priority_queue,
                    (priority, neighbor)
                )

                came_from[neighbor] = current

    return None


if __name__ == "__main__":

    obstacles = {
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4),
        (6, 4), (6, 5)
    }

    grid = WarehouseGrid(
        width=10,
        height=10,
        obstacles=obstacles
    )

    start = (0, 0)
    goal = (8, 8)

    path = astar(grid, start, goal)

    print("\n===== AGV PATHFINDING =====")

    if path:
        print("Starting position:", start)
        print("Destination:", goal)
        print("Calculated path:", path)
        print("Total movements:", len(path) - 1)
    else:
        print("No available path found.")
