import sys


def parse_thresholds(args):
    min_temp = 18.0
    max_temp = 22.0
    if len(args) >= 3:
        try:
            t1 = float(args[1])
            t2 = float(args[2])
            min_temp, max_temp = min(t1, t2), max(t1, t2)
        except ValueError:
            print("Error: Thresholds must be valid numbers.", file=sys.stderr)
            sys.exit(1)
    elif len(args) == 2:
        try:
            target = float(args[1])
            min_temp = target - 1.0
            max_temp = target + 1.0
        except ValueError:
            print("Error: Threshold must be a valid number.", file=sys.stderr)
            sys.exit(1)
    return min_temp, max_temp


def main():
    min_temp, max_temp = parse_thresholds(sys.argv)
    indoor_temp = None
    action = "nothing"

    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue
            try:
                outside_temp = float(line)
            except ValueError:
                continue

            if indoor_temp is None:
                indoor_temp = outside_temp

            if indoor_temp < min_temp:
                action = "heating"
            elif indoor_temp > max_temp:
                action = "cooling"
            else:
                if action == "heating" and indoor_temp >= (min_temp + max_temp) / 2:
                    action = "nothing"
                elif action == "cooling" and indoor_temp <= (min_temp + max_temp) / 2:
                    action = "nothing"

            if action == "heating":
                indoor_temp += 0.5
            elif action == "cooling":
                indoor_temp -= 0.5
            else:
                if indoor_temp < outside_temp:
                    indoor_temp = min(outside_temp, indoor_temp + 0.25)
                elif indoor_temp > outside_temp:
                    indoor_temp = max(outside_temp, indoor_temp - 0.25)

            indoor_temp = round(indoor_temp, 2)
            print(f"{outside_temp} - {action} - {indoor_temp}", flush=True)
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()