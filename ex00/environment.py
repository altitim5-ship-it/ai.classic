import sys
import time
import math
import random


def get_season_config(season_arg):
    s = season_arg.strip().lower()
    seasons = {
        "1": (10.0, 5.0),
        "winter": (10.0, 5.0),
        "2": (16.0, 6.0),
        "spring": (16.0, 6.0),
        "3": (28.0, 7.0),
        "summer": (28.0, 7.0),
        "4": (17.0, 5.5),
        "autumn": (17.0, 5.5),
        "fall": (17.0, 5.5),
    }
    return seasons.get(s)


def main():
    if len(sys.argv) != 2:
        print("Error: Please provide a season (winter, spring, summer, autumn or 1-4).", file=sys.stderr)
        sys.exit(1)

    config = get_season_config(sys.argv[1])
    if config is None:
        print("Error: Invalid season. Choose winter, spring, summer, autumn or 1-4.", file=sys.stderr)
        sys.exit(1)

    base_temp, amplitude = config
    slices_per_day = 48
    step = 0

    try:
        while True:
            angle = (2 * math.pi * (step % slices_per_day)) / slices_per_day - (math.pi / 2)
            noise = random.uniform(-0.3, 0.3)
            temp = round(base_temp + amplitude * math.sin(angle) + noise, 2)
            print(temp, flush=True)
            step += 1
            time.sleep(1)
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()