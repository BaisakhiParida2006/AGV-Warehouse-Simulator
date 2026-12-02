
# AGV Warehouse Fleet & Pick-Path Simulator

## Project Overview
An object-oriented Warehouse Digital Twin and AGV Fleet Simulation system that models warehouse racks, automated guided vehicles, pick orders, pathfinding, collision avoidance, telemetry analytics and congestion forecasting.

## Technologies Used
- Python
- NumPy and Pandas
- Matplotlib and Seaborn
- Numba
- Scikit-learn
- Statsmodels and Patsy
- PySpark
- Java
- Setuptools and Wheel

## Project Structure

AGV_Warehouse_Simulator/
- data/                 Input datasets
- src/                  Source modules
- outputs/reports/      Generated reports and models
- outputs/charts/       Generated charts and animations
- dist/                 Built Python wheel package
- main.py               Main digital twin demonstration
- pyproject.toml        Package build configuration
- README.md             Project documentation

## Implemented Features

1. Warehouse Digital Twin using OOP classes.
2. AGV fleet and pick-order simulation.
3. Collision detection and custom exceptions.
4. Pandas-based warehouse analytics.
5. Statistical analysis using Statsmodels and Patsy.
6. Predictive analytics using Scikit-learn.
7. Grid-based occupancy and collision-avoidance processing.
8. Numba-optimized A* pathfinding.
9. AGV telemetry recording using CSV.
10. Animated warehouse heatmap visualization.
11. Multi-warehouse telemetry analytics using PySpark.
12. Fleet Efficiency Auditor packaged as a Python wheel.
13. Neural-network-based congestion forecasting using Scikit-learn MLPRegressor.

## How to Run

Activate the virtual environment:

    .\venv\Scripts\Activate.ps1

Run the main simulator:

    python main.py

Run analytics:

    python -m src.analytics

Run optimized pathfinding:

    python -m src.optimized_pathfinding

Run telemetry:

    python -m src.telemetry

Run warehouse animation:

    python -m src.warehouse_animation

Run Spark analytics:

    python -m src.spark_analytics

Run congestion forecasting:

    python -m src.congestion_forecasting

## Important Implementation Notes

- Telemetry is stored in CSV format instead of HDF5 because the current Python environment did not support installing h5py.
- The multi-warehouse Spark demonstration uses simulated copies of the initial warehouse telemetry for WH-02 and WH-03.
- Congestion forecasting uses Scikit-learn MLPRegressor as an alternative to TensorFlow/Keras because TensorFlow was unavailable for the installed Python version.
- Analytics datasets are generated for demonstration and testing purposes.

## Package Build

Build the Fleet Auditor wheel:

    python -m build --wheel

Install the generated package:

    python -m pip install --force-reinstall --no-deps dist/agv_fleet_auditor-1.0.0-py3-none-any.whl

## Output Files

- agv_telemetry.csv
- spark_warehouse_report.csv
- spark_robot_report.csv
- congestion_model.pkl
- warehouse_animation.gif
- Fleet Auditor wheel package
