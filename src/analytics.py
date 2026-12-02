import pandas as pd


def analyze_warehouse():
    # Load warehouse order data
    df = pd.read_csv("data/orders.csv")

    print("\n===== WAREHOUSE ORDER DATA =====")
    print(df)

    # Analysis 1: Order wave batching
    print("\n===== ORDER WAVE ANALYSIS =====")

    wave_analysis = (
        df.groupby("order_wave")
        .agg(
            total_orders=("order_id", "count"),
            total_items=("quantity", "sum"),
            average_pick_time=("pick_time", "mean")
        )
        .reset_index()
    )

    print(wave_analysis)

    # Analysis 2: Pick station bottleneck
    print("\n===== PICK STATION BOTTLENECK =====")

    station_analysis = (
        df.groupby("pick_station")
        .agg(
            total_orders=("order_id", "count"),
            total_pick_time=("pick_time", "sum"),
            average_pick_time=("pick_time", "mean")
        )
        .reset_index()
        .sort_values("total_pick_time", ascending=False)
    )

    print(station_analysis)

    bottleneck = station_analysis.iloc[0]

    print("\nPotential bottleneck station:")
    print(bottleneck["pick_station"])

    return wave_analysis, station_analysis


if __name__ == "__main__":
    analyze_warehouse()
