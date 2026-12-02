import numpy as np
from numpy.lib.stride_tricks import as_strided
from numba import vectorize, int32


# Warehouse cell states
FREE = 0
OBSTACLE = 1
AGV = 2
TARGET = 3


def create_warehouse_grid():
    """Create a 10 x 10 warehouse grid."""

    grid = np.zeros((10, 10), dtype=np.int32)

    # Add rack obstacles
    obstacles = [
        (3, 2), (3, 3), (3, 4),
        (4, 4), (5, 4), (6, 4), (6, 5)
    ]

    for x, y in obstacles:
        grid[y, x] = OBSTACLE

    grid[0, 0] = AGV
    grid[0, 9] = AGV

    grid[8, 8] = TARGET

    return grid


def get_neighborhood_view(grid):
    """
    Create a sliding 3 x 3 neighborhood view.

    as_strided creates a view using the original
    array's memory strides. It does not copy data.
    """

    rows, cols = grid.shape

    neighborhoods = as_strided(
        grid,
        shape=(rows - 2, cols - 2, 3, 3),
        strides=(
            grid.strides[0],
            grid.strides[1],
            grid.strides[0],
            grid.strides[1]
        ),
        writeable=False
    )

    return neighborhoods


@vectorize([int32(int32, int32)])
def transition_rule(current_state, neighbor_count):
    """
    Numba vectorized state transition.

    A free cell becomes a candidate AGV cell
    when it has at least one neighboring AGV.
    """

    if current_state == FREE and neighbor_count > 0:
        return AGV

    return current_state


def run_grid_engine():

    grid = create_warehouse_grid()

    print("\n===== ORIGINAL WAREHOUSE GRID =====")
    print(grid)

    # Get neighborhood views
    neighborhoods = get_neighborhood_view(grid)

    print("\n===== NEIGHBORHOOD VIEW =====")
    print("Shape:", neighborhoods.shape)

    # Count AGVs in every 3 x 3 neighborhood
    agv_counts = (
        neighborhoods == AGV
    ).sum(axis=(2, 3)).astype(np.int32)

    print("\n===== AGV NEIGHBOR COUNTS =====")
    print(agv_counts)

    # Demonstrate Numba vectorized transition
    center_grid = grid[1:-1, 1:-1]

    updated_grid = transition_rule(
        center_grid,
        agv_counts
    )

    print("\n===== UPDATED GRID =====")
    print(updated_grid)

    print("\nGrid engine completed successfully!")


if __name__ == "__main__":
    run_grid_engine()
