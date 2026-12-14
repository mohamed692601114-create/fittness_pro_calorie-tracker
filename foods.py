foods = {
    "rice": {"calories": 130, "protein": 2.7, "carbs": 28.0, "fat": 0.3},
    "chicken": {"calories": 165, "protein": 31.0, "carbs": 0.0, "fat": 3.6},
    "egg": {"calories": 155, "protein": 13.0, "carbs": 1.1, "fat": 11.0},
    "oats": {"calories": 389, "protein": 16.9, "carbs": 66.3, "fat": 6.9},
    "banana": {"calories": 89, "protein": 1.1, "carbs": 22.8, "fat": 0.3},
    "apple": {"calories": 52, "protein": 0.3, "carbs": 13.8, "fat": 0.2},
    "beef": {"calories": 250, "protein": 26.0, "carbs": 0.0, "fat": 15.0},
    "salmon": {"calories": 208, "protein": 20.0, "carbs": 0.0, "fat": 13.0},
    "bread": {"calories": 265, "protein": 9.0, "carbs": 49.0, "fat": 3.2},
    "milk": {"calories": 42, "protein": 3.4, "carbs": 5.0, "fat": 1.0},
    "yogurt": {"calories": 59, "protein": 10.0, "carbs": 3.6, "fat": 0.4},
    "almonds": {"calories": 579, "protein": 21.2, "carbs": 21.6, "fat": 49.9},
    "potato": {"calories": 77, "protein": 2.0, "carbs": 17.0, "fat": 0.1},
    "pasta": {"calories": 131, "protein": 5.0, "carbs": 25.0, "fat": 1.1},
    "broccoli": {"calories": 34, "protein": 2.8, "carbs": 6.6, "fat": 0.4},
}

def show_food(name):
    f = foods[name]
    print(name, "|", f["calories"], "cal |", f["protein"], "P |", f["carbs"], "C |", f["fat"], "F")

def search_food(text):
    return [n for n in foods if text.strip().lower() in n]

def add_food(name, calories, protein, carbs, fat):
    name = name.strip().lower()
    if name == "" or name in foods:
        return False
    foods[name] = {"calories": calories, "protein": protein, "carbs": carbs, "fat": fat}
    return True

def read_number(msg):
    while True:
        try:
            n = float(input(msg))
            if n >= 0:
                return n
        except ValueError:
            pass
        print("Invalid number")

def menu():
    while True:
        print("\n1) show all ")
        print("2) search")
        print("3)add")
        print("4)exit")
        c = input("choose: ").strip()
        if c == "1":
            for n in foods:
                show_food(n)
        elif c == "2":
            r = search_food(input("Name: "))
            for n in r:
                show_food(n)
            if not r:
                print("Not found")
        elif c == "3":
            ok = add_food(input("Name: "), read_number("Calories: "), read_number("Protein: "),
                          read_number("Carbs: "), read_number("Fat: "))
            print("Added" if ok else "Empty or exists")
        elif c == "4":
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    menu()