"""Task 3: BMI, BMR and TDEE calculations."""

# Multiplier applied to BMR to get daily calories, based on how active the user is.
ACTIVITY_LEVELS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}


# What it does: converts a value to a float and makes sure it is positive.
# Tell the doctor: "Every calculation uses this one helper to check its inputs.
# Text instead of a number, None, zero, negative values, or NaN are caught with
# try/except and raised as a clear ValueError message."
def to_positive_number(value, name):
    """Return value as a positive float, or raise ValueError with a clear message."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a number")
    if not 0 < number < float("inf"):
        raise ValueError(f"{name} must be a positive number")
    return number


# What it does: calculates BMI = weight (kg) / height (m) squared.
# Tell the doctor: "Height comes in centimeters, so I divide by 100 to get meters.
# Because height is validated first, it can never be zero, so there is no
# division-by-zero error."
def calculate_bmi(weight, height):
    """Return the BMI. weight in kg, height in cm."""
    weight = to_positive_number(weight, "Weight")
    height = to_positive_number(height, "Height")
    height_m = height / 100
    return weight / (height_m ** 2)


# What it does: turns a BMI number into a text category.
# Tell the doctor: "Standard WHO ranges: under 18.5 underweight, under 25
# normal, under 30 overweight, otherwise obese."
def bmi_category(bmi):
    """Return the BMI category as text."""
    bmi = to_positive_number(bmi, "BMI")
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    return "Obese"


# What it does: calculates BMR (calories the body burns at rest) using the
# Mifflin-St Jeor equation.
# Tell the doctor: "The formula is the same for both genders except the last
# constant: +5 for male, -161 for female. I accept male/m and female/f in any
# letter case, and reject anything else instead of silently treating it as female."
def calculate_bmr(weight, height, age, gender):
    """Return the BMR in calories per day. weight in kg, height in cm, age in years."""
    weight = to_positive_number(weight, "Weight")
    height = to_positive_number(height, "Height")
    age = to_positive_number(age, "Age")

    gender = str(gender).strip().lower()
    if gender not in ("male", "m", "female", "f"):
        raise ValueError("Gender must be 'male' or 'female'")

    base = 10 * weight + 6.25 * height - 5 * age
    if gender in ("male", "m"):
        return base + 5
    return base - 161


# What it does: calculates TDEE (total calories burned per day, including
# activity) = BMR x activity multiplier.
# Tell the doctor: "The multiplier comes from the ACTIVITY_LEVELS dictionary.
# If the activity name is not in it, the KeyError is caught and a clear message
# lists the valid options."
def calculate_tdee(bmr, activity):
    """Return the TDEE in calories per day."""
    bmr = to_positive_number(bmr, "BMR")
    activity = str(activity).strip().lower().replace(" ", "_")
    try:
        return bmr * ACTIVITY_LEVELS[activity]
    except KeyError:
        options = ", ".join(ACTIVITY_LEVELS)
        raise ValueError(f"Activity must be one of: {options}")


# ---------------- DEMO (runs only when this file is run directly) ----------------
# It does not run when another file imports calculator.py, so it will not
# print anything extra inside the main program.
if __name__ == "__main__":
    weight = 60
    height = 165
    age = 22
    gender = "female"
    activity = "moderate"

    try:
        bmi = calculate_bmi(weight, height)
        bmr = calculate_bmr(weight, height, age, gender)
        tdee = calculate_tdee(bmr, activity)

        print("BMI:", round(bmi, 1), bmi_category(bmi))
        print("BMR:", round(bmr))
        print("TDEE:", round(tdee))
    except ValueError as error:
        print("Error:", error)