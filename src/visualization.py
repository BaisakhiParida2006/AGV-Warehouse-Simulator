import matplotlib.pyplot as plt
import numpy as np


def show_warehouse():

    grid = np.zeros((10, 10))

    # Rack obstacles
    obstacles = [
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4), (6, 4), (6, 5)
    ]

    for x, y in obstacles:
        grid[y, x] = 1

    # AGV locations
    grid[0, 0] = 2
    grid[0, 9] = 3

    plt.figure(figsize=(8, 7))

    plt.imshow(grid, cmap="viridis", origin="lower")

    plt.xticks(range(10))
    plt.yticks(range(10))

    plt.grid(True, color="white", linewidth=0.5)

    plt.title("Warehouse AGV Fleet Simulation")
    plt.xlabel("Warehouse X Coordinate")
    plt.ylabel("Warehouse Y Coordinate")

    plt.colorbar(
        label="0: Free | 1: Rack | 2/3: AGV"
    )

    plt.tight_layout()
    plt.savefig("outputs/charts/warehouse_grid.png")
    plt.show()


if __name__ == "__main__":
    show_warehouse()
