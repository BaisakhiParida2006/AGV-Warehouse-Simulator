import csv
from pathlib import Path


class TelemetryRecorder:

    def __init__(self):
        self.records = []

    def record(self, step, robot):
        self.records.append({
            "step": step,
            "robot_id": robot.bot_id,
            "x": robot.x,
            "y": robot.y,
            "status": robot.status
        })

    def save_csv(self):

        output = Path("outputs/reports")
        output.mkdir(parents=True, exist_ok=True)

        filename = output / "agv_telemetry.csv"

        if not self.records:
            print("No telemetry records available.")
            return

        with open(filename, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.records[0].keys()
            )

            writer.writeheader()
            writer.writerows(self.records)

        print("Telemetry saved:", filename)


if __name__ == "__main__":

    from src.warehouse import AGVBot

    robot = AGVBot("AGV-01", 0, 0)

    recorder = TelemetryRecorder()

    positions = [
        (0, 0),
        (1, 0),
        (1, 1),
        (2, 1),
        (2, 2)
    ]

    for step, position in enumerate(positions):

        robot.x, robot.y = position
        robot.status = "Moving"

        recorder.record(step, robot)

    recorder.save_csv()

    print("Total snapshots:", len(recorder.records))
