def parse_timers(raw_timers: str) -> list[int]:
    """Parse comma-separated survey timers from a string."""
    return [int(value) for value in raw_timers.strip().split(",")]

# def simulate_surveys(parsed-timers: list[int], days: int) -> int:
