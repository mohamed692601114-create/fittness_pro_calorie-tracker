from user_profile import load_profile, get_activity_factor, ask_number

GOAL_ADJUSTMENTS = {"lose": -500, "maintain": 0, "gain": 300}

MACRO_SPLIT = {
    "lose":     {"protein": 0.35, "carbs": 0.40, "fat": 0.25},
    "maintain": {"protein": 0.25, "carbs": 0.50, "fat": 0.25},
    "gain":     {"protein": 0.30, "carbs": 0.50, "fat": 0.20},
}

CAL_PER_GRAM = {"protein": 4, "carbs": 4, "fat": 9}


def calculate_tdee(profile):
    # BMR (Mifflin-St Jeor) x activity factor
    bmr = 10 * profile["weight"] + 6.25 * profile["height"] - 5 * profile["age"]
    if profile["gender"] == "male":
        bmr += 5
    else:
        bmr -= 161
    return bmr * get_activity_factor(profile)


def calculate_goal_calories(tdee, goal):
    if goal not in GOAL_ADJUSTMENTS or tdee <= 0:
        raise ValueError
    return max(tdee + GOAL_ADJUSTMENTS[goal], 1200)


def calculate_macros(target, goal):
    return {
        m: round(target * r / CAL_PER_GRAM[m])
        for m, r in MACRO_SPLIT[goal].items()
    }


def compare_with_goal(consumed, target):
    diff = consumed - target
    percent = round(consumed / target * 100, 1)
    return diff, percent


# ===== Run =====
if __name__ == "__main__":
    try:
        profile = load_profile()
        TDEE = calculate_tdee(profile)  # fails if profile is None
        GOAL = profile["goal"]
        CONSUMED = ask_number("How many calories did you eat today? ")

        target = calculate_goal_calories(TDEE, GOAL)
        macros = calculate_macros(target, GOAL)
        diff, percent = compare_with_goal(CONSUMED, target)

        print(f"Goal: {GOAL}")
        print(f"TDEE: {round(TDEE)} kcal")
        print(f"Target calories: {round(target)} kcal")
        print(f"Consumed: {CONSUMED} kcal ({percent}% of target)")
        print(f"Difference from target: {round(diff)} kcal")
        print(f"Protein: {macros['protein']} g")
        print(f"Carbs: {macros['carbs']} g")
        print(f"Fat: {macros['fat']} g")
    except (TypeError, KeyError, ValueError):
        print("No valid profile found, run user_profile.py first")
