from pathlib import Path

from src.bcis_exercise.survey_simulation import parse_timers, simulate_surveys


def main() -> None:
    raw = Path("input.txt").read_text(encoding="utf-8")
    initial_timers = parse_timers(raw)

    part_1 = simulate_surveys(initial_timers, 80)
    part_2 = simulate_surveys(initial_timers, 256)

    print(f"Part 1 (80 days): {part_1}")
    print(f"Part 2 (256 days): {part_2}")


if __name__ == "__main__":
    main()