# Calculator
dash = "=" * 5
print(f"{dash} START CALCULATOR {dash}\n")

while True:
    print("\n1. Start New Calculation")
    print("2. Continue Previous Calculation")
    print("3. View Calculation History")
    print("4. Clear Calculation History")
    print("5. Exit")

    while True:
        choice = input("\nEnter 1 to 5 for the calculation: ").strip()
        # Validate choice
        if not choice.isdecimal():
            print("Invalid!!! Enter number only")
            continue
        choice = int(choice)
        if not (1 <= choice <= 5):
            print("Invalid!!! Enter number 1 to 5")
            continue
        break

    if choice == 1:
        print(f"\n{dash} NEW CALCULATION {dash}")
        num1 = input("Enter number 1: ")
        num2 = input("Enter number 2: ")
        print(f"You entered {num1} and {num2}")
    elif choice == 2:
        break
    elif choice == 3:
        break
    elif choice == 4:
        break
    elif choice == 5:
        print(f"\n{dash} CALCULATOR EXITING {dash}\n")
        break
