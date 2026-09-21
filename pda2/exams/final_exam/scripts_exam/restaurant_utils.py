def tip_percentage(bill, tip):
    """Return the tip as a percentage of the bill."""
    return (tip / bill) * 100


def classify_service(wait_minutes):
    """Classify service quality based on wait time in minutes."""
    if wait_minutes < 10:
        return "excellent"
    elif wait_minutes < 20:
        return "good"
    elif wait_minutes < 30:
        return "average"
    else:
        return "poor"


def daily_summary(covers, avg_ticket):
    """Return a summary dict for a day's service."""
    return {
        "revenue": covers * avg_ticket,
        "covers": covers,
        "avg_ticket": avg_ticket,
    }


if __name__ == "__main__":
    print("=== Restaurant Utils Demo ===")
    print(f"Tip %: {tip_percentage(85.0, 12.75):.1f}%")
    print(f"Service: {classify_service(15)}")
    print(f"Summary: {daily_summary(150, 42.0)}")
