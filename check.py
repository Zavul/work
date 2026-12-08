while True:
    user_input = input("Enter an integer: ")
    try:
        number = int(user_input)  # Use float(user_input) for decimals
        print(f"Success! You entered {number}")
        break
    except ValueError:
        print("Invalid input. Please enter a valid whole number.")
