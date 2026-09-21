import sys
import pandas as pd


def find_peak_hours(df, top_n=3):
    """Find the hours with the most total orders.

    Args:
        df: DataFrame with 'hour' and 'orders' columns.
        top_n: Number of top hours to return.

    Returns:
        DataFrame with top_n hours sorted by total orders descending.
    """
    hourly_totals = df.groupby("hour")["orders"].sum().reset_index()
    hourly_totals.columns = ["hour", "total_orders"]
    return hourly_totals.nlargest(top_n, "total_orders")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python peak_hours.py <csv_path> [top_n]")
        print("Example: python peak_hours.py orders.csv 5")
        sys.exit(1)

    csv_path = sys.argv[1]
    top_n = int(sys.argv[2]) if len(sys.argv) > 2 else 3

    df = pd.read_csv(csv_path)
    result = find_peak_hours(df, top_n)

    print(f"Top {top_n} Peak Hours:")
    print("=" * 30)
    for _, row in result.iterrows():
        print(f"  Hour {int(row['hour']):>2}:00 — {int(row['total_orders'])} orders")
