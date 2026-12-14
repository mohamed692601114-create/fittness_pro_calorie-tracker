import json
from datetime import date

WORKOUTS_FILE = "workouts.json"

CALORIES_PER_MINUTE = {
    "walking": 4,
    "running": 10,
    "cycling": 8,
    "swimming": 9,
    "jump rope": 12,
}

EXERCISES = list(CALORIES_PER_MINUTE.keys())


def load_workouts():
    try:
        with open(WORKOUTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_workouts(workouts):
    with open(WORKOUTS_FILE, "w", encoding="utf-8") as f:
        json.dump(workouts, f, ensure_ascii=False, indent=2)


def read_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("please enter a number greater than 0")
                continue
            return value
        except ValueError:
            print("invalid input, please enter a number")


def choose_exercise():
    print("\nChoose your workout:")
    for i, name in enumerate(EXERCISES, start=1):
        print(f"{i}. {name}")

    while True:
        choice = input("Enter number (1-5): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(EXERCISES):
            return EXERCISES[int(choice) - 1]
        print("invalid choice, please pick a number from 1 to 5")


def add_workout():
    name = choose_exercise()
    minutes = read_number("minutes: ")

    # حساب السعرات تلقائيًا
    burned = minutes * CALORIES_PER_MINUTE[name]

    workouts = load_workouts()
    workouts.append({
        "name": name,
        "minutes": minutes,
        "calories_burned": burned,
        "date": str(date.today()),
    })
    save_workouts(workouts)
    print(f"\nYou burned {burned:g} calories")
    print(f"Saved: {name} - {minutes:g} min")


if __name__ == "__main__":
    add_workout()