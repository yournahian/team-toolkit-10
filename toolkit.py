def calculator():
    print("\n--- Basic Calculator ---")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    # Deliberate mistake for review: using minus instead of plus
    print(f"Addition result: {a + b}")
    print(f"Multiplication result: {a * b}")

def unit_converter():
    print("\n--- KM to Miles Converter ---")
    km = float(input("Enter distance in Kilometers: "))
    miles = km * 0.621371
    print(f"{km} KM = {miles:.2f} Miles")

def gpa_calculator():
    print("\n--- GPA Calculator ---")
    n = int(input("How many courses? "))
    total_points = 0
    for i in range(n):
        gp = float(input(f"Enter grade point for course {i+1} (out of 4.0): "))
        total_points += gp
    print(f"Your GPA is: {total_points / n:.2f}")

   tasks = []
def todo_list():
    print("\n--- Simple To-Do List ---")
    task = input("Enter a new task to add: ")
    tasks.append(task)
    print("Current Tasks:")
    for idx, t in enumerate(tasks, 1):
        print(f"{idx}. {t}")

def main():
    while True:
        print("\n=== TEAM TOOLKIT ===")
        print("1. Calculator (Nahin)")
        print("2. Unit Converter (Nahin)")
        print("3. GPA Calculator (Arini)")
        print("4. To-Do List (Arini)")
        print("5. Exit")
        choice = input("Select an option (1-5): ")
        if choice == '1': calculator()
        elif choice == '2': unit_converter()
        elif choice == '3': gpa_calculator()
        elif choice == '4': todo_list()
        elif choice == '5': break
        else: print("Invalid choice!")

if __name__ == "__main__":
    main()
    print(10 / 0)