"""Task 9: storage (save/load JSON) + daily and weekly reports."""

import json
from datetime import date, timedelta

FILE = "fitness_data.json"


# ---------------- STORAGE ----------------

# What it does: returns a fresh, empty data structure.
# Tell the doctor: "I keep the empty structure in one place, so load_data
# does not repeat it and every part of the program starts from the same shape."
def empty_data():
    """Return an empty data structure."""
    return {"meals": {}, "workouts": {}, "goal": {}}


# What it does: reads the JSON file and returns the data as a dictionary.
# Tell the doctor: "If the file is missing, corrupted, unreadable, or has the
# wrong format, the program does not crash. It starts with empty data and
# prints a message. That is handled with try/except."
def load_data():
    """Load data from the JSON file (or start with empty data)."""
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            print("File has the wrong format. Starting with empty data.")
            return empty_data()
        return data
    except FileNotFoundError:
        # First run: the file does not exist yet.
        return empty_data()
    except json.JSONDecodeError:
        print("File is corrupted. Starting with empty data.")
        return empty_data()
    except OSError:
        print("Error: could not read the file. Starting with empty data.")
        return empty_data()


# What it does: writes the data dictionary to the JSON file.
# Tell the doctor: "indent=4 makes the file easy to read. If saving fails
# (no permission, disk problem), the error is caught and the program continues.
# The function returns True if it saved and False if it failed."
def save_data(data):
    """Save data to the JSON file. Return True on success, False on failure."""
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print("Data saved.")
        return True
    except OSError:
        print("Error: could not save the file.")
        return False
    except TypeError as e:
        print(f"Error: data cannot be saved as JSON ({e}).")
        return False


# ---------------- REPORTS ----------------

# What it does: adds up the calories eaten and the calories burned on one day.
# Tell the doctor: "Both reports use this one function, so the calculation is
# written once. If the data is missing a key or has a non-number value, it
# prints a message and returns (0, 0) instead of crashing."
def day_totals(data, day):
    """Return (calories eaten, calories burned) for one day."""
    try:
        eaten = sum(m["calories"] for m in data["meals"].get(day, []))
        burned = sum(w["calories_burned"] for w in data["workouts"].get(day, []))
        return eaten, burned
    except KeyError as e:
        print(f"Missing key in data: {e}")
        return 0, 0
    except (TypeError, AttributeError):
        print("Data has a wrong format (a calories value is not a number).")
        return 0, 0


# What it does: prints the report for one day: eaten, burned, net, and how many
# calories remain from the daily goal. If no day is given, it uses today.
# Tell the doctor: "net = eaten - burned. The goal is optional: if the user has
# not set one, the report says so instead of failing. An invalid date is
# caught and reported."
def daily_report(data, day=None):
    """Print the report for one day (default: today)."""
    day = day or date.today().isoformat()

    try:
        date.fromisoformat(day)  # makes sure the date looks like YYYY-MM-DD
    except (ValueError, TypeError):
        print("Error: date must be in the format YYYY-MM-DD.")
        return

    eaten, burned = day_totals(data, day)
    net = eaten - burned

    print(f"--- Daily Report: {day} ---")
    print(f"Calories eaten:  {eaten}")
    print(f"Calories burned: {burned}")
    print(f"Net calories:    {net}")

    try:
        target = data["goal"]["calorie_target"]
        print(f"Goal: {target} | Remaining: {target - net}")
    except (KeyError, TypeError):
        print("No calorie goal set.")


# What it does: prints one line per day for the last 7 days (oldest first),
# then the totals and the daily average of calories eaten.
# Tell the doctor: "It loops over the last 7 days, calls day_totals for each
# day, and adds up the results. Days without data count as 0."
def weekly_report(data):
    """Print the report for the last 7 days."""
    total_eaten = total_burned = 0
    print("--- Weekly Report (last 7 days) ---")

    for i in range(6, -1, -1):
        day = (date.today() - timedelta(days=i)).isoformat()
        eaten, burned = day_totals(data, day)
        total_eaten += eaten
        total_burned += burned
        print(f"{day}: eaten {eaten} | burned {burned}")

    print(f"Total eaten: {total_eaten} | Total burned: {total_burned}")
    print(f"Daily average eaten: {total_eaten / 7:.0f}")


# ---------------- DEMO (fake data for testing) ----------------
# This part runs only when you run this file directly (not when main.py
# imports it). It creates fake data for 4 days, saves it, loads it back,
# and prints both reports to prove everything works.
if __name__ == "__main__":
    today = date.today()

    data = {"meals": {}, "workouts": {}, "goal": {"calorie_target": 2000}}

    # fake data for the last 4 days
    fake_meals = [1800, 2200, 1950, 2100]
    fake_burned = [400, 250, 500, 300]

    for i in range(4):
        day = (today - timedelta(days=i)).isoformat()
        data["meals"][day] = [
            {"name": "Breakfast", "calories": fake_meals[i] // 4},
            {"name": "Lunch", "calories": fake_meals[i] // 2},
            {"name": "Dinner", "calories": fake_meals[i] // 4},
        ]
        data["workouts"][day] = [
            {"name": "Running", "duration": 30, "calories_burned": fake_burned[i]}
        ]

    save_data(data)

    loaded = load_data()      # test loading from the file
    daily_report(loaded)
    print()
    weekly_report(loaded)