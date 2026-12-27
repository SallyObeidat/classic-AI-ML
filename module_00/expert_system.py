import sys

# Check command-line arguments
if len(sys.argv) != 3:
    print("Usage: python expert_system.py <min_temp> <max_temp>")
    sys.exit(1)

# Get comfort zone limits
try:
    min_temp = float(sys.argv[1])
    max_temp = float(sys.argv[2])
except ValueError:
    print("Error: Temperatures must be numbers.")
    sys.exit(1)

# Validate comfort zone
if min_temp >= max_temp:
    print("Error: Minimum temperature must be lower than maximum temperature.")
    sys.exit(1)

# Initialize indoor temperature
indoor_temp = None

# Read outdoor temperatures from standard input
for line in sys.stdin:
    try:
        outdoor_temp = float(line.strip())
    except ValueError:
        continue

    # Initialize indoor temperature with first outdoor reading
    if indoor_temp is None:
        indoor_temp = outdoor_temp

    # Determine the required action
    if indoor_temp < min_temp:
        action = "Heating"
        indoor_temp += 0.5

    elif indoor_temp > max_temp:
        action = "Cooling"
        indoor_temp -= 0.5

    else:
        action = "Nothing"

        # Indoor temperature moves gradually towards outdoor temperature
        if indoor_temp < outdoor_temp:
            indoor_temp += 0.25
        elif indoor_temp > outdoor_temp:
            indoor_temp -= 0.25

    # Display the results
    print(
        f"Outdoor: {outdoor_temp:.2f}°C | "
        f"Action: {action} | "
        f"Indoor: {indoor_temp:.2f}°C",
        flush=True
    )