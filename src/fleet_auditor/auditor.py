import pandas as pd


class FleetAuditor:

    def __init__(self, telemetry_file):
        self.telemetry_file = telemetry_file
        self.data = pd.read_csv(telemetry_file)

    def total_snapshots(self):
        return len(self.data)

    def total_robots(self):
        return self.data["robot_id"].nunique()

    def warehouse_distance(self):
        self.data["distance"] = (
            self.data["x"] ** 2 + self.data["y"] ** 2
        ) ** 0.5

        return self.data["distance"].sum()

    def generate_report(self):
        return {
            "total_snapshots": self.total_snapshots(),
            "total_robots": self.total_robots(),
            "total_distance": float(round(self.warehouse_distance(), 2))
        }


if __name__ == "__main__":
    auditor = FleetAuditor(
        "outputs/reports/agv_telemetry.csv"
    )

    print("\n===== FLEET EFFICIENCY AUDIT =====")

    for key, value in auditor.generate_report().items():
        print(f"{key}: {value}")