# Project: Daily Fitness & Calorie Planner
# Task 2: User Profile (user_profile.py)
# Description: user data (age, weight, height, goal) - create, show, edit, save and load

import hashlib
import json

FILE_NAME = "profile.json"
ACCOUNTS_FILE = "accounts.json"

ACTIVITY_FACTORS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9
}


def create_profile(name, age, gender, weight, height, activity, goal):
    profile = {
        "name": name,
        "age": age,
        "gender": gender,
        "weight": weight,
        "height": height,
        "activity": activity,
        "goal": goal
    }
    return profile


def show_profile(profile):
    print("\n=== Your Profile ===")
    print("Name:", profile["name"])
    print("Age:", profile["age"])
    print("Gender:", profile["gender"])
    print("Weight:", profile["weight"], "kg")
    print("Height:", profile["height"], "cm")
    print("Activity:", profile["activity"])
    print("Goal:", profile["goal"])


def edit_profile(profile, field, new_value):
    profile[field] = new_value
    return profile


def save_profile(profile):
    file = open(FILE_NAME, "w")
    json.dump(profile, file, indent=4)
    file.close()


def load_profile():
    try:
        file = open(FILE_NAME, "r")
        profile = json.load(file)
        file.close()
        return profile
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def get_activity_factor(profile):
    return ACTIVITY_FACTORS[profile["activity"]]


def _hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_accounts():
    try:
        with open(ACCOUNTS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_accounts(accounts):
    with open(ACCOUNTS_FILE, "w", encoding="utf-8") as file:
        json.dump(accounts, file, indent=4)


def register_account(username, password, profile):
    username = username.strip().lower()
    if not username or not password:
        return False, "Username and password cannot be empty."
    accounts = load_accounts()
    if username in accounts:
        return False, "Username already exists. Please choose another."
    accounts[username] = {
        "username": username,
        "password_hash": _hash_password(password),
        "profile": profile,
        "daily_calorie_goal": 500.0,
        "burned_today": 0.0,
        "active_minutes_today": 0,
        "fitness_goal": "Build healthy habits",
        "meal_items": [],
    }
    save_accounts(accounts)
    return True, "Account created successfully!"


def authenticate_account(username, password):
    username = username.strip().lower()
    accounts = load_accounts()
    account = accounts.get(username)
    if not account or account.get("password_hash") != _hash_password(password):
        return None
    return account


def update_account_data(username, **updates):
    username = username.strip().lower()
    accounts = load_accounts()
    if username not in accounts:
        return False
    accounts[username].update(updates)
    save_accounts(accounts)
    return True


# ===== Functions that ask the user =====

def ask_number(message):
    # keep asking until the user types a positive number
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Please enter a number bigger than 0")
        except ValueError:
            print("Please enter a valid number")


def ask_age(message):
    # keep asking until the user types a whole number (int) bigger than 0
    while True:
        text = input(message)
        try:
            age = int(text)
            if age > 0:
                return age
            print("Age must be bigger than 0")
        except ValueError:
            print("Age must be a whole number (int), example: 20")


def ask_choice(message, options):
    # keep asking until the user types one of the options
    while True:
        answer = input(message).strip().lower()
        if answer in options:
            return answer
        print("Please choose one of:", ", ".join(options))


def ask_profile():
    print("=== Create your profile ===")
    name = input("Enter your name: ")
    age = ask_age("Enter your age: ")
    gender = ask_choice("Enter your gender (male/female): ", ["male", "female"])
    weight = ask_number("Enter your weight (kg): ")
    height = ask_number("Enter your height (cm): ")
    print("Activity levels: sedentary, light, moderate, active, very_active")
    activity = ask_choice("Enter your activity level: ", list(ACTIVITY_FACTORS.keys()))
    goal = ask_choice("Enter your goal (lose/maintain/gain): ", ["lose", "maintain", "gain"])
    return create_profile(name, age, gender, weight, height, activity, goal)


# ===== Run =====
if __name__ == "__main__":
    my_profile = ask_profile()
    show_profile(my_profile)

    save_profile(my_profile)
    print("\nProfile saved to", FILE_NAME)

    loaded = load_profile()
    print("Loaded from file:", loaded)

    print("Activity factor:", get_activity_factor(my_profile))

    answer = input("\nDo you want to edit your weight? (yes/no): ").strip().lower()
    if answer == "yes":
        new_weight = ask_number("Enter your new weight (kg): ")
        my_profile = edit_profile(my_profile, "weight", new_weight)
        save_profile(my_profile)
        show_profile(load_profile())
