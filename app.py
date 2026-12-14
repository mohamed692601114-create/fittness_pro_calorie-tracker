import streamlit as st
from calculator import calculate_bmi, bmi_category, calculate_bmr, calculate_tdee 
from foods import foods, search_food, add_food
from exercises import exercises, add_exercise, calculate_burned
from user_profile import (
    create_profile,
    register_account,
    authenticate_account,
    update_account_data,
)


# 1. إعدادات الصفحة
st.set_page_config(
    page_title="Fitness Pro",
    page_icon="assets/app_icon.jpg",
    layout="wide"
)

def _load_user_into_session(account):
    st.session_state["current_user"] = account["username"]
    st.session_state["profile"] = account["profile"]
    st.session_state["daily_calorie_goal"] = float(account.get("daily_calorie_goal", 500.0))
    st.session_state["burned_today"] = float(account.get("burned_today", 0.0))
    st.session_state["active_minutes_today"] = int(account.get("active_minutes_today", 0))
    st.session_state["fitness_goal"] = account.get("fitness_goal", "Build healthy habits")
    st.session_state["meal_items"] = account.get("meal_items", [])


if "current_user" not in st.session_state:
    logo_col, title_col = st.columns([1, 5])
    with logo_col:
        st.image("assets/app_icon.jpg", width=110)
    with title_col:
        st.title("FITNESS PRO")
        st.write("Sign in to your personal account or create a new one to save your fitness data.")

    auth_tab1, auth_tab2 = st.tabs(["Sign In", "Create Account"])

    with auth_tab1:
        with st.form("login_form"):
            login_user = st.text_input("Username")
            login_pass = st.text_input("Password", type="password")
            login_btn = st.form_submit_button("Sign In")

            if login_btn:
                account = authenticate_account(login_user, login_pass)
                if account:
                    _load_user_into_session(account)
                    st.success("Signed in successfully!")
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

    with auth_tab2:
        with st.form("register_form"):
            reg_user = st.text_input("Choose a Username")
            reg_pass = st.text_input("Choose a Password", type="password")
            reg_pass2 = st.text_input("Confirm Password", type="password")

            st.subheader("Your Initial Profile")
            reg_name = st.text_input("Full Name")
            reg_age = st.number_input("Age", min_value=13, max_value=100, value=20)
            reg_gender = st.selectbox("Gender", ["male", "female"])
            reg_weight = st.number_input("Weight (kg)", min_value=1.0, value=70.0)
            reg_height = st.number_input("Height (cm)", min_value=1.0, value=170.0)
            reg_activity = st.selectbox(
                "Activity Level",
                ["sedentary", "light", "moderate", "active", "very_active"],
                index=2,
            )
            reg_goal = st.selectbox("Goal", ["lose", "maintain", "gain"], index=1)

            reg_btn = st.form_submit_button("Create Account")

            if reg_btn:
                if not reg_name.strip():
                    st.error("Please enter your name.")
                elif reg_pass != reg_pass2:
                    st.error("Passwords do not match.")
                else:
                    new_prof = create_profile(
                        reg_name.strip(),
                        reg_age,
                        reg_gender,
                        reg_weight,
                        reg_height,
                        reg_activity,
                        reg_goal,
                    )
                    ok, msg = register_account(reg_user, reg_pass, new_prof)
                    if ok:
                        account = authenticate_account(reg_user, reg_pass)
                        _load_user_into_session(account)
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)

    st.stop()


# Sidebar Navigation
current_profile = st.session_state["profile"]
st.sidebar.image("assets/app_icon.jpg", width=90)
st.sidebar.title("FITNESS PRO")
st.sidebar.caption(f"Signed in as: **{current_profile['name']}** (`@{st.session_state['current_user']}`)")
if st.sidebar.button("Sign Out"):
    for key in [
        "current_user",
        "profile",
        "daily_calorie_goal",
        "burned_today",
        "active_minutes_today",
        "fitness_goal",
        "meal_items",
    ]:
        st.session_state.pop(key, None)
    st.rerun()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "My Profile",
        "Calories Calculator",
        "Food & Meals",
        "Workout Plans",
        "Goals & Progress"
    ]
)

# 2. تصميم الألوان والخلفية
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101426, #19152e);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

[data-testid="stMetric"] {
    background: #24213b;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #55418c;
}

[data-testid="stMetricValue"] {
    color: #b99aff;
}

.stButton > button {
    background: linear-gradient(90deg, #7041c5, #a16bea);
    color: white;
    border: none;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Dashboard
if page == "Dashboard":
    profile = st.session_state["profile"]

    d_logo, d_title = st.columns([1, 7])
    with d_logo:
        st.image("assets/app_icon.jpg", width=90)
    with d_title:
        st.title("FITNESS PRO")

    if profile:
        st.subheader(f"Welcome Back, {profile['name']}!")
        st.write("Here is your actual project overview.")

        try:
            weight = float(profile["weight"])
            height = float(profile["height"])
            age = int(profile["age"])
            gender = str(profile["gender"]).capitalize()
            activity = profile["activity"]

            bmr = calculate_bmr(
                weight, height, age, gender
            )

            burned_today = st.session_state.get(
                "burned_today", 0.0
            )

            daily_goal = st.session_state.get(
                "daily_calorie_goal", 500.0
            )
            goal_percentage = (burned_today / daily_goal) * 100 if daily_goal > 0 else 0.0

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Zero-Effort Calories (BMR)",
                    f"{bmr:,.0f} kcal"
                )

            with col2:
                st.metric(
                    "Calories Burned Today",
                    f"{burned_today:,.1f} kcal"
                )

            with col3:
                st.metric(
                    "Daily Goal Achieved",
                    f"{goal_percentage:.1f}%",
                    f"{burned_today:,.1f} / {daily_goal:,.0f} kcal"
                )

            st.progress(min(goal_percentage / 100, 1.0))

        except (KeyError, TypeError, ValueError) as error:
            st.error(f"Could not calculate dashboard data: {error}")

        st.divider()
        st.subheader("Your Saved Profile")

        st.write(f"Name: {profile['name']}")
        st.write(f"Age: {profile['age']}")
        st.write(f"Activity: {profile['activity']}")
        st.write(f"Goal: {profile['goal']}")

    else:
        st.info("No profile found. Please create your profile first.")
# My Profile
if page == "My Profile":
    st.title("👤 My Profile")
    st.write("Create and manage your personal profile.")

    profile = st.session_state["profile"]

    with st.form("profile_form"):

        name = st.text_input(
            "Your Name",
            value=profile.get("name", "") if profile else ""
        )

        age = st.number_input(
            "Your Age",
            min_value=13,
            max_value=100,
            value=int(profile.get("age", 18)) if profile else 18
        )

        gender = st.selectbox(
            "Gender",
            ["male", "female"],
            index=["male", "female"].index(
                profile.get("gender", "male")
            ) if profile and profile.get("gender", "male") in ["male", "female"] else 0
        )

        weight = st.number_input(
            "Weight (kg)",
            min_value=1.0,
            value=float(profile.get("weight", 70)) if profile else 70.0
        )

        height = st.number_input(
            "Height (cm)",
            min_value=1.0,
            value=float(profile.get("height", 170)) if profile else 170.0
        )

        activities = [
            "sedentary",
            "light",
            "moderate",
            "active",
            "very_active"
        ]

        activity = st.selectbox(
            "Activity Level",
            activities,
            index=activities.index(
                profile.get("activity", "moderate")
            ) if profile and profile.get("activity", "moderate") in activities else 2
        )

        goals = ["lose", "maintain", "gain"]

        goal = st.selectbox(
            "Goal",
            goals,
            index=goals.index(
                profile.get("goal", "maintain")
            ) if profile and profile.get("goal", "maintain") in goals else 1
        )

        submitted = st.form_submit_button("Save Profile")

        if submitted:
            if name.strip():
                new_profile = create_profile(
                    name.strip(),
                    age,
                    gender,
                    weight,
                    height,
                    activity,
                    goal
                )

                st.session_state["profile"] = new_profile
                update_account_data(st.session_state["current_user"], profile=new_profile)

                st.success("Profile saved successfully!")
                st.rerun()

            else:
                st.error("Please enter your name.")
# Calories Calculator
if page == "Calories Calculator":
    profile = st.session_state.get("profile") or {}

    st.title("🔥 Calories Calculator")
    st.write("Calculate your body measurements")

    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        value=float(profile.get("weight", 86))
    )

    height = st.number_input(
        "Height (cm)",
        min_value=1.0,
        value=float(profile.get("height", 181))
    )

    age = st.number_input(
        "Age",
        min_value=13,
        max_value=100,
        value=18
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    activity_options = {
        "Sedentary": "sedentary",
        "Light": "light",
        "Moderate": "moderate",
        "Active": "active",
        "Very Active": "very_active"
    }

    activity = st.selectbox(
        "Activity Level",
        list(activity_options.keys())
    )

    if st.button("Calculate"):
        try:
            bmi = calculate_bmi(weight, height)
            category = bmi_category(bmi)
            bmr = calculate_bmr(
                weight, height, age, gender
            )
            tdee = calculate_tdee(
                bmr,
                activity_options[activity]
            )

            st.metric("BMI", round(bmi, 1))
            st.write("BMI Category:", category)
            st.metric("BMR", round(bmr))
            st.metric("TDEE", round(tdee))

        except ValueError as error:
            st.error(str(error))


# Food & Meals
if page == "Food & Meals":
    st.title("🍎 Food & Meals")
    st.write("Explore food calorie ratios (per gram & per 100g) and calculate your meals")

    tab1, tab2, tab3 = st.tabs(["Food Database (Ratios)", "Meal Calculator", "Add New Food"])

    with tab1:
        st.subheader("Available Foods & Calorie Ratios")

        search = st.text_input("🔍 Search for food")

        if search:
            results = search_food(search)
        else:
            results = list(foods.keys())

        if results:
            for name in results:
                food = foods[name]
                cal_per_gram = food["calories"] / 100.0

                with st.expander(f"{name.title()} — 100 g = {food['calories']} kcal ({cal_per_gram:.2f} kcal/g)"):
                    col1, col2, col3, col4 = st.columns(4)

                    col1.metric("Per 100 g", f'{food["calories"]} kcal')
                    col2.metric("Per 1 g", f'{cal_per_gram:.2f} kcal')
                    col3.metric("Protein (100 g)", f'{food["protein"]} g')
                    col4.metric("Carbs / Fat (100 g)", f'{food["carbs"]}g / {food["fat"]}g')
        else:
            st.info("No food found.")

    with tab2:
        st.subheader("Calculate Your Meal")

        selected_food = st.selectbox(
            "Choose Food",
            list(foods.keys()),
            format_func=lambda x: f"{x.title()} ({foods[x]['calories']} kcal / 100g)"
        )
        grams = st.number_input("Amount (grams)", min_value=1.0, value=100.0, step=10.0)

        food_data = foods[selected_food]
        ratio = grams / 100.0
        calc_cal = food_data["calories"] * ratio
        calc_p = food_data["protein"] * ratio
        calc_c = food_data["carbs"] * ratio
        calc_f = food_data["fat"] * ratio

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Calories", f"{calc_cal:.1f} kcal")
        m2.metric("Protein", f"{calc_p:.1f} g")
        m3.metric("Carbs", f"{calc_c:.1f} g")
        m4.metric("Fat", f"{calc_f:.1f} g")

        if st.button("Add to Meal"):
            meal_items = st.session_state.get("meal_items", [])
            meal_items.append({
                "food": selected_food.title(),
                "grams": grams,
                "calories": calc_cal,
                "protein": calc_p,
                "carbs": calc_c,
                "fat": calc_f,
            })
            st.session_state["meal_items"] = meal_items
            update_account_data(st.session_state["current_user"], meal_items=meal_items)
            st.success(f"Added {grams:.0f}g of {selected_food.title()} ({calc_cal:.1f} kcal) to your meal!")

        meal_items = st.session_state.get("meal_items", [])
        if meal_items:
            st.divider()
            st.subheader("Current Meal Summary")
            for idx, item in enumerate(meal_items, 1):
                st.write(f"{idx}. **{item['food']}** — {item['grams']:.0f} g = {item['calories']:.1f} kcal")

            total_cal = sum(i["calories"] for i in meal_items)
            total_p = sum(i["protein"] for i in meal_items)
            total_c = sum(i["carbs"] for i in meal_items)
            total_f = sum(i["fat"] for i in meal_items)

            t1, t2, t3, t4 = st.columns(4)
            t1.metric("Total Calories", f"{total_cal:.1f} kcal")
            t2.metric("Total Protein", f"{total_p:.1f} g")
            t3.metric("Total Carbs", f"{total_c:.1f} g")
            t4.metric("Total Fat", f"{total_f:.1f} g")

            if st.button("Clear Meal"):
                st.session_state["meal_items"] = []
                update_account_data(st.session_state["current_user"], meal_items=[])
                st.rerun()

    with tab3:
        st.subheader("Add New Food (values per 100g)")

        new_name = st.text_input("Food Name")
        calories = st.number_input("Calories (per 100g)", min_value=0.0)
        protein = st.number_input("Protein (g per 100g)", min_value=0.0)
        carbs = st.number_input("Carbs (g per 100g)", min_value=0.0)
        fat = st.number_input("Fat (g per 100g)", min_value=0.0)

        if st.button("Add Food"):
            if add_food(new_name, calories, protein, carbs, fat):
                st.success("Food added successfully!")
                st.rerun()
            else:
                st.error("Food name is empty or already exists.")

# Workout Plans
if page == "Workout Plans":
    st.title("🏋️ Workout Plans")
    st.write("Explore exercises and track your workout activity")

    tab1, tab2 = st.tabs(["Exercise Database", "Add Exercise"])

    with tab1:
        st.subheader(f"Available Exercises ({len(exercises)})")

        ex_cols = st.columns(3)
        for idx, (name, calories) in enumerate(exercises.items()):
            with ex_cols[idx % 3]:
                st.metric(
                    name.title(),
                    f"{calories} cal/min"
                )

        st.divider()
        st.subheader("Calculate Burned Calories")

        selected_exercise = st.selectbox(
            "Choose Exercise",
            list(exercises.keys())
        )

        minutes = st.number_input(
            "Duration (minutes)",
            min_value=1,
            value=30
        )

        if st.button("Calculate Burned Calories"):
            burned = calculate_burned(
                selected_exercise,
                minutes
            )

            st.session_state["burned_today"] = (
                st.session_state.get("burned_today", 0.0)
                + burned
            )

            st.session_state["active_minutes_today"] = (
                st.session_state.get("active_minutes_today", 0)
                + minutes
            )

            update_account_data(
                st.session_state["current_user"],
                burned_today=st.session_state["burned_today"],
                active_minutes_today=st.session_state["active_minutes_today"],
            )

            st.success(
                f"Estimated calories burned: {burned:.1f} kcal"
            )
            st.info("Workout added to your Dashboard!")
    with tab2:
        st.subheader("Add New Exercise")

        exercise_name = st.text_input("Exercise Name")

        exercise_calories = st.number_input(
            "Calories Burned Per Minute",
            min_value=0.1,
            value=5.0
        )

        if st.button("Add Exercise"):
            try:
                add_exercise(
                    exercise_name,
                    exercise_calories
                )
                st.success("Exercise added successfully!")
                st.rerun()

            except ValueError as error:
                st.error(str(error))                       


# Goals & Progress
if page == "Goals & Progress":
    st.title("🎯 Goals & Progress")
    st.write("Set and edit your daily calorie burn goal freely, and track your achievements")

    tab1, tab2 = st.tabs(["Daily Calorie Goal", "Fitness Focus"])

    with tab1:
        st.subheader("Set or Edit Your Daily Calorie Burn Goal")

        current_daily_goal = st.session_state.get("daily_calorie_goal", 500.0)
        new_daily_goal = st.number_input(
            "Daily Calorie Burn Goal (kcal)",
            min_value=1.0,
            value=float(current_daily_goal),
            step=50.0
        )

        if st.button("Save Daily Goal"):
            st.session_state["daily_calorie_goal"] = float(new_daily_goal)
            update_account_data(
                st.session_state["current_user"],
                daily_calorie_goal=float(new_daily_goal),
            )
            st.success(f"Daily goal updated to {new_daily_goal:,.0f} kcal!")

        st.divider()
        burned_today = st.session_state.get("burned_today", 0.0)
        active_goal = st.session_state.get("daily_calorie_goal", 500.0)
        goal_pct = (burned_today / active_goal) * 100 if active_goal > 0 else 0.0

        st.progress(min(goal_pct / 100, 1.0))

        c1, c2, c3 = st.columns(3)
        c1.metric("Burned Today", f"{burned_today:,.1f} kcal")
        c2.metric("Daily Goal", f"{active_goal:,.0f} kcal")
        c3.metric("Goal Achieved", f"{goal_pct:.1f}%")

        if goal_pct >= 100:
            st.success(f"Awesome! You achieved {goal_pct:.1f}% of your daily goal!")
        else:
            st.info(f"{max(active_goal - burned_today, 0):,.1f} kcal remaining to reach your daily goal.")

    with tab2:
        st.subheader("Choose Your Fitness Focus")

        goal_options = {
            "Build healthy habits": "habits",
            "Improve fitness": "fitness",
            "Stay active": "active"
        }

        selected_goal = st.selectbox(
            "What is your main focus?",
            list(goal_options.keys())
        )

        if st.button("Save Focus"):
            st.session_state["fitness_goal"] = selected_goal
            update_account_data(
                st.session_state["current_user"],
                fitness_goal=selected_goal,
            )
            st.success("Your fitness focus has been saved!")

        st.divider()
        st.subheader("Your Current Focus")
        st.info(st.session_state.get("fitness_goal", "No focus selected yet"))