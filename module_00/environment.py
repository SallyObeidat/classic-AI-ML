import sys
import time

# Check command-line arguments
if len(sys.argv) != 2:
    print("Usage: python environment.py <season>")
    sys.exit(1)

# Get the season
season_input = sys.argv[1].lower()

# Convert number to season name
season_numbers = {
    "1": "spring",
    "2": "summer",
    "3": "autumn",
    "4": "winter"
}

season = season_numbers.get(season_input, season_input)

# Validate the season
if season not in ["spring", "summer", "autumn", "winter"]:
    print("Invalid season!")
    sys.exit(1)

# Reference temperatures for each season
temperatures = {
    "spring": [8, 9, 11, 14, 17, 20, 22, 23, 22, 19, 15, 11],
    "summer": [20, 21, 23, 26, 29, 32, 35, 37, 36, 33, 28, 23],
    "autumn": [12, 13, 14, 16, 18, 20, 21, 20, 18, 16, 14, 12],
    "winter": [-2, -1, 0, 2, 4, 6, 7, 6, 5, 3, 1, -1]
}

# Select temperatures for the chosen season
daily_temperatures = temperatures[season]

# Generate 48 temperature readings (one every 30 minutes)
for k in range(len(daily_temperatures)):
    start = daily_temperatures[k]
    end = daily_temperatures[(k + 1) % len(daily_temperatures)]

    difference = end - start
    step = difference / 4

    for j in range(4):
        temperature = start + (step * j)
        print(temperature)
        time.sleep(1)