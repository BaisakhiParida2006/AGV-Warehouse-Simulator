import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation, PillowWriter


def animate_warehouse():

    grid = np.zeros((10, 10))

    obstacles = [
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4), (6, 4), (6, 5)
    ]

    for x, y in obstacles:
        grid[y, x] = 1

    # Example AGV routes
    path1 = [
        (0, 0), (1, 0), (2, 0),
        (2, 1), (2, 2), (2, 3),
        (2, 4), (2, 5), (3, 5),
        (4, 5), (5, 5), (5, 6),
        (6, 6), (7, 6), (8, 6),
        (8, 7), (8, 8)
    ]

    path2 = [
        (9, 0), (9, 1), (9, 2),
        (9, 3), (9, 4), (9, 5),
        (8, 5), (7, 5), (7, 6),
        (7, 7), (7, 8), (7, 9),
        (6, 9), (5, 9), (4, 9),
        (3, 9), (2, 9), (1, 9),
        (1, 8)
    ]

    fig, ax = plt.subplots(figsize=(8, 7))

    def update(frame):

        ax.clear()

        display_grid = grid.copy()

        # Show first AGV
        p1 = path1[min(frame, len(path1) - 1)]
        display_grid[p1[1], p1[0]] = 2

        # Show second AGV
        p2 = path2[min(frame, len(path2) - 1)]
        display_grid[p2[1], p2[0]] = 3

        ax.imshow(
            display_grid,
            cmap="viridis",
            origin="lower",
            vmin=0,
            vmax=3
        )

        ax.set_title(f"Warehouse AGV Heatmap - Step {frame + 1}")

        ax.set_xticks(range(10))
        ax.set_yticks(range(10))

        ax.grid(True, color="white", linewidth=0.5)

        ax.set_xlabel("Warehouse X")
        ax.set_ylabel("Warehouse Y")

    animation = FuncAnimation(
        fig,
        update,
        frames=max(len(path1), len(path2)),
        interval=500,
        repeat=True
    )

    output = "outputs/charts/warehouse_animation.gif"

    animation.save(
        output,
        writer=PillowWriter(fps=2)
    )

    print("Animation saved:", output)

    plt.show()


if __name__ == "__main__":
    animate_warehouse()
