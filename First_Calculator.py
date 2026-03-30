print("\n\n\n\n\nPreston First Mini Calculator\n\n\n\n\n")

# --- YOUR AWESOME FUNCTIONS ---
def cal_addition():
    number_1 = int(input("Please enter your first number: "))
    number_2 = int(input("Please enter your second number: "))
    addition = number_1 + number_2
    return addition

def cal_subtraction():
    number_1 = int(input("Please enter your first number: "))
    number_2 = int(input("Please enter your second number: "))
    subtraction = number_1 - number_2
    return subtraction

def cal_multiplication():
    number_1 = int(input("Please enter your first number: "))
    number_2 = int(input("Please enter your second number: "))
    multiplication = number_1 * number_2
    return multiplication

def cal_division():
    number_1 = int(input("Please enter your first number: "))
    number_2 = int(input("Please enter your second number: "))
    division = number_1 / number_2
    return division

while True:
    print('\n================================')
    print('Please select your desired operation:')
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    operation = input("Please enter your choice: ")

    # --- EVERYTHING INSIDE THE LOOP MUST BE INDENTED ---
    if operation == "1":
        result = cal_addition()
        print("Your addition is: ", result)

    elif operation == "2":
        result = cal_subtraction()
        print("Your subtraction is: ", result)

    elif operation == "3":
        result = cal_multiplication()
        print("Your multiplication is: ", result)

    elif operation == "4":
        result = cal_division()
        print("Your division is: ", result)

    # This is how we break the loop and let the user leave!
    elif operation == "5":
        print("Exiting the calculator. Goodbye!")
        break

    else:
        print("Invalid choice. Please pick 1-5.")