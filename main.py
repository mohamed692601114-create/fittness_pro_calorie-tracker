#step 1 :استدعي الدوال الباقية 
import user_profile
import meals
import workouts
import storage_report


#step 2 : عرض المنيو اللي يظهر للمستخدم
def show_menu():
    print("1) user profile :")
    print("2) add meals:")
    print("3) add workouts:")
    print("4) daily summery")
    print("5) weekly report")
    print("0) exite")

#step 3 : main functionال 
def main():
    while True:
        show_menu()
        try:
            choice = int(input("choose a num:"))
        except ValueError:
            print("pleas enter a num only ")
            continue
        if choice == 1 :
            my_profile = user_profile.ask_profile()
            user_profile.show_profile(my_profile)
            user_profile.save_profile(my_profile)
        elif choice == 2 :
            meals.add_meal()
        elif choice == 3 :
            workouts.add_workout()
        elif choice == 4:
            storage_report.daily_report(storage_report.load_data())
        elif choice == 5 :
            storage_report.weekly_report(storage_report.load_data())
        elif choice == 0 : 
            print("good bye")
            break 
        else:
            print ("invalid choice")    

#step 4: run the program
if __name__=="__main__":
    main()           
