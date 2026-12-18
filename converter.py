"""Command-line unit converter for length, weight, and temperature."""

LENGTH_TO_METERS = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "inch": 0.0254,
}

WEIGHT_TO_KG = {
    "kg": 1.0,
    "g": 0.001,
    "lb": 0.45359237,
}

TEMPERATURE_UNITS = {"c", "f", "k"}


def convert_length(value, from_unit, to_unit):
    """Convert a length value between km, m, cm, and inch."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()
    if from_unit not in LENGTH_TO_METERS or to_unit not in LENGTH_TO_METERS:
        raise ValueError("Unknown length unit. Use km, m, cm, or inch.")
    meters = value * LENGTH_TO_METERS[from_unit]
    return meters / LENGTH_TO_METERS[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert a weight value between kg, g, and lb."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()
    if from_unit not in WEIGHT_TO_KG or to_unit not in WEIGHT_TO_KG:
        raise ValueError("Unknown weight unit. Use kg, g, or lb.")
    kilograms = value * WEIGHT_TO_KG[from_unit]
    return kilograms / WEIGHT_TO_KG[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K)."""
    from_unit = from_unit.strip().lower()
    to_unit = to_unit.strip().lower()
    if from_unit not in TEMPERATURE_UNITS or to_unit not in TEMPERATURE_UNITS:
        raise ValueError("Unknown temperature unit. Use C, F, or K.")

    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (0 K).")

    if to_unit == "c":
        return celsius
    if to_unit == "f":
        return (celsius * 9 / 5) + 32
    return celsius + 273.15


def read_number():
    """Keep asking until the user enters a valid numeric value."""
    while True:
        raw_value = input("Enter value: ").strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Please enter a number, such as 12 or 3.5.")


def read_unit(prompt, allowed_units):
    """Keep asking until the user enters one of the supported units."""
    while True:
        unit = input(prompt).strip().lower()
        if unit in allowed_units:
            return unit
        print("Unknown unit. Choose from: " + ", ".join(sorted(allowed_units)))


def run_conversion(category):
    """Read conversion details, perform the conversion, and display the result."""
    if category == "1":
        print("Length units: km, m, cm, inch")
        units = LENGTH_TO_METERS
        conversion = convert_length
    elif category == "2":
        print("Weight units: kg, g, lb")
        units = WEIGHT_TO_KG
        conversion = convert_weight
    else:
        print("Temperature units: C, F, K")
        units = TEMPERATURE_UNITS
        conversion = convert_temperature

    from_unit = read_unit("Convert from: ", units)
    to_unit = read_unit("Convert to: ", units)

    while True:
        value = read_number()
        try:
            result = conversion(value, from_unit, to_unit)
            print(f"{value:g} {from_unit} = {result:.4f} {to_unit}")
            return
        except ValueError as error:
            print(f"Sorry, {error} Please enter the value again.")


def main():
    """Run the menu until the user chooses to quit."""
    while True:
        print("\n=== SMART UNIT CONVERTER ===")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "4":
            print("Thank you for using Smart Unit Converter!")
            break
        if choice in {"1", "2", "3"}:
            run_conversion(choice)
        else:
            print("Invalid menu choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
