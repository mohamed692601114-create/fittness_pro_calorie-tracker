# Exercises database: calories burned per minute (approximate)
exercises = {
    "walking": 4,
    "running": 10,
    "cycling": 8,
    "swimming": 9,
    "jump rope": 12,
    "hiit": 13,
    "weightlifting": 6,
    "yoga": 3,
    "pilates": 4,
    "rowing": 9,
    "elliptical": 8,
    "stair climbing": 9,
    "hiking": 7,
    "dancing": 6,
    "boxing": 11,
    "basketball": 8,
    "football": 9,
    "tennis": 8,
    "stretching": 2.5,
    "burpees": 11,
}


def show_exercises():
    for name, calories in exercises.items():
        print(f"{name}: {calories} cal/min")


def add_exercise(name, calories):
    name = name.strip().lower()
    calories = float(calories)  # raises ValueError if not a number
    if not name:
        raise ValueError("Name cannot be empty")
    if not 0 < calories < float("inf"):
        raise ValueError("Calories must be a positive number")
    if name in exercises:
        raise ValueError("Exercise already exists")
    exercises[name] = calories 


def get_calories(name):
    return exercises[name.strip().lower()]  # raises KeyError if not found


def calculate_burned(name, minutes):
    minutes = float(minutes)
    if not 0 < minutes < float("inf"):
        raise ValueError("Minutes must be a positive number")
    return get_calories(name) * minutes


def exercises_menu():
    while True:
        print("\n1)show")
        print("2)add")
        print("3)search")
        print("4)calculate")
        print("0)back")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                show_exercises()
            elif choice == "2":
                add_exercise(input("Name: "), input("Calories per minute: "))
                print("Added successfully")
            elif choice == "3":
                print(get_calories(input("Name: ")), "cal/min")
            elif choice == "4":
                burned = calculate_burned(input("Name: "), input("Minutes: "))
                print(f"Burned: {burned:.1f} calories")
            elif choice == "0":
                break
            else:
                print("Invalid choice")
        except ValueError as error:
            print("Error:", error)
        except KeyError:
            print("Error: Exercise not found")


if __name__ == "__main__":
    exercises_menu()