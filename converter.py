LENGTH_TO_METERS = {"km": 1000, "m": 1, "cm": 0.01, "inch": 0.0254, }
WEIGHT_TO_KG = {"kg": 1, "g": 0.001, "lb": 0.45359237}

TEMP_TO_C = {
    "C": lambda x: x,
    "F": lambda x: (x - 32) * 5 / 9,
    "K": lambda x: x - 273.15,
}
C_TO_TEMP = {
    "C": lambda x: x,
    "F": lambda x: x * 9 / 5 + 32,
    "K": lambda x: x + 273.15,
}

ABSOLUTE_ZERO_C = -273.15
TOLERANCE = 1e-9  # absorbs tiny float errors at the limit

def convert_length(value, from_u, to_u):
    """Convert a length from one unit to another and return the result."""
    if from_u not in LENGTH_TO_METERS or to_u not in LENGTH_TO_METERS:
        raise ValueError("Unknown length unit")
    meters = value * LENGTH_TO_METERS[from_u]
    return meters / LENGTH_TO_METERS[to_u]

def convert_weight(value, from_u, to_u):
    """Convert a weight from one unit to another and return the result."""
    if from_u not in WEIGHT_TO_KG or to_u not in WEIGHT_TO_KG:
        raise ValueError("Unknown weight unit")
    kg = value * WEIGHT_TO_KG[from_u]
    return kg / WEIGHT_TO_KG[to_u]

def convert_temperature(value, from_u, to_u):
    """Convert a temperature between C, F and K and return the result."""
    from_u = from_u.upper()
    to_u = to_u.upper()
    if from_u not in TEMP_TO_C or to_u not in C_TO_TEMP:
        raise ValueError("Unknown temperature unit")
    celsius = TEMP_TO_C[from_u](value)
    if celsius < ABSOLUTE_ZERO_C - TOLERANCE:
        raise ValueError("Temperature cannot be below absolute zero")
    return C_TO_TEMP[to_u](celsius)

def get_number():
    """Ask the user for a number until they enter a valid one."""
    while True:
        text = input("Enter a value: ")
        try:
            return float(text)
        except ValueError:
            print("That is not a valid number. Try again.")

def main():
    """Run the menu loop until the user quits."""
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")
        choice = input("Choose an option (1-4): ")

        if choice == "4":
            print("Goodbye!")
            break
        if choice not in ("1", "2", "3"):
            print("Invalid choice, try again.")
            continue

        value = get_number()
        from_u = input("From unit: ")
        to_u = input("To unit: ")

        try:
            if choice == "1":
                result = convert_length(value, from_u, to_u)
                print(f"{value} {from_u} = {result} {to_u}")
            elif choice == "2":
                result = convert_weight(value, from_u, to_u)
                print(f"{value} {from_u} = {result} {to_u}")
            elif choice == "3":
                result = convert_temperature(value, from_u, to_u)
                print(f"{value} {from_u} = {result} {to_u}")
        except ValueError as error:
            print(f"Error: {error}")

if __name__ == "__main__":
    main()