from src.pathfinding import WarehouseGrid, astar
from src.warehouse import DeadlockCollisionError


class MultiAGVSimulation:
    def __init__(self, grid, robots):
        self.grid = grid
        self.robots = robots

    def run(self, destinations):
        paths = {}

        # Calculate an individual path for each robot
        for robot in self.robots:
            start = robot.get_position()
            goal = destinations[robot.bot_id]

            paths[robot.bot_id] = astar(
                self.grid, start, goal
            )

            if paths[robot.bot_id] is None:
                raise ValueError(
                    f"No path found for {robot.bot_id}"
                )

        print("\n===== MULTI-AGV SIMULATION =====")

        max_steps = max(len(path) for path in paths.values())

        for step in range(1, max_steps):
            print(f"\nStep {step}")

            occupied = {
                robot.get_position()
                for robot in self.robots
            }

            proposed_positions = {}

            # Propose each robot's next position
            for robot in self.robots:
                path = paths[robot.bot_id]

                if step < len(path):
                    proposed_positions[robot.bot_id] = path[step]
                else:
                    proposed_positions[robot.bot_id] = robot.get_position()

            # Prevent two robots entering the same cell
            proposed_values = list(proposed_positions.values())

            for robot in self.robots:
                target = proposed_positions[robot.bot_id]

                other_targets = [
                    position
                    for other_id, position in proposed_positions.items()
                    if other_id != robot.bot_id
                ]

                if proposed_values.count(target) > 1:
                    print(
                        robot.bot_id,
                        "waiting: another AGV wants the same cell"
                    )
                    continue

                if target in occupied and target != robot.get_position():
                    print(
                        robot.bot_id,
                        "waiting: destination currently occupied"
                    )
                    continue

                robot.x, robot.y = target
                robot.status = "Moving"

                print(
                    robot.bot_id,
                    "position:",
                    robot.get_position()
                )

        print("\n===== FINAL POSITIONS =====")

        for robot in self.robots:
            print(robot.bot_id, robot.get_position())


if __name__ == "__main__":

    from src.warehouse import AGVBot

    obstacles = {
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4),
        (6, 4), (6, 5)
    }

    grid = WarehouseGrid(10, 10, obstacles)

    robot1 = AGVBot("AGV-01", 0, 0)
    robot2 = AGVBot("AGV-02", 9, 0)

    robots = [robot1, robot2]

    destinations = {
        "AGV-01": (8, 8),
        "AGV-02": (1, 8)
    }

    simulation = MultiAGVSimulation(grid, robots)

    simulation.run(destinations)
