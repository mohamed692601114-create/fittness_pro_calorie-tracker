#step 1 : نستدعي مكتبة جيسون
#نستخدم مكتبة جيسون لتخزين البيانات في ملف عشان تفضل محفوظة بعد قفل البرنامج 
import json 
#step2:#بنستدعي ديت من ديت تايم عشان نسجل تاريخ كل وجبة عشان نقدر نطلع تقرير يومي واسبوعي 
from datetime import date  


#بنحط اسم ملف الحفظ في ثابت واحد ع  الكود يبقى اسهل فالتعديل 
MEALS_FILE ="meals.json"


#step3:    م بنعمل دالة تحمل الوجبات مهمتها نفصل القراءة في دالة مستقلة ع نعيد استخدامها ف اكتر من مكان 
def load_meals():
    try:
        with open(MEALS_FILE, "r" , encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("meals file is corrupted.starting with an empty list")
        return[]



#بتاخد قايمة الوجبات وتكتبها فملف 
def save_meals(meals):
    with open(MEALS_FILE, "w" ,encoding="utf-8")as f:
        json.dump(meals, f , ensure_ascii=False,indent=2)



#دالة للتحقق من الارقام 
def read_number(prompt):
    while True:
        try :
            value= float(input(prompt))
            if value < 0: 
                print("value cannot be negative")
                continue
            return value
        except ValueError:
            print("please enter a num only")

def add_meal():
    name= input("meal name: ").strip()
    if not name:
        print("meal name cannot be empty.")
        return
    meal={
"name":name,
"calories":read_number("calories:"),
"protein":read_number("protein (g):"),
"carbs":read_number("carbs (g):"),
"fat":read_number("fat (g):"),
"date": str(date.today()),

    }


    meals = load_meals()
    meals.append(meal)
    save_meals(meals)
    print("meal saved")

#task 5: