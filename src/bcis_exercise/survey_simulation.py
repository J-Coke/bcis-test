def parse_timers(raw_timers: str) -> list[int]:
    """Parse comma-separated survey timers from a string."""
    return [int(value) for value in raw_timers.strip().split(",")]

def simulate_surveys(parsed_timers: list[int], days: int) -> int:
    """
    Simulate survey growth over a number of days.

    Instead of tracking every survey individually, this groups surveys by their
    timer value (0–9) and keeps a count for each bucket. Each day the counts are
    shifted down to represent the timer decreasing, and surveys at timer 0 both
    reset to 7 and create new surveys at 9.

    This is more efficient than updating a list of individual surveys because
    the number of surveys grows very large over time. By working with a fixed
    set of counters, memory stays constant and the runtime depends only on the
    number of simulated days.
    """

    timer_counts = [0] * 10

    for timer in parsed_timers:
        timer_counts[timer]+=1
    
    for _ in range(days):
        reproducing = timer_counts[0]
        
        for timer in range(9):
            timer_counts[timer] = timer_counts[timer + 1]
        
        timer_counts[9] = 0 
        timer_counts[7] += reproducing
        timer_counts[9] += reproducing
    return sum(timer_counts)
