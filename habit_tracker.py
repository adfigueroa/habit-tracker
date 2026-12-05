

habits = []

def add_habit(name):
    habits.append(name)
    print(f"Added habit: {name}")

def view_habits():
    if not habits:
        print("No habits tracked yet.")
    else:
        print("Your habits:")
        for i, habit in enumerate(habits, 1):
            print(f"  {i}. {habit}")

add_habit("Exercise")
add_habit("Read")
view_habits()

