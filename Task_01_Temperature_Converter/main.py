
# =============================================
# PRODIGY INFOTECH - TASK 01
# SMART TEMPERATURE CONVERTER
# =============================================

import json
from pathlib import Path

# JSON history file
HISTORY_FILE = Path(__file__).with_name("history.json")

# Absolute zero limits
ABSOLUTE_ZERO = {
    "C": -273.15,
    "F": -459.67,
    "K": 0
}

# Conversion history
conversion_history = []


def validate_temperature(value, unit):
    """Validate temperature based on absolute zero."""

    if value < ABSOLUTE_ZERO[unit]:
        raise ValueError(
            f"Temperature cannot be below absolute zero "
            f"({ABSOLUTE_ZERO[unit]} {unit})."
        )

    return True


def convert_temperature(value, unit):
    """Convert temperature into Celsius, Fahrenheit and Kelvin."""

    unit = unit.upper()

    if unit not in ["C", "F", "K"]:
        raise ValueError("Invalid temperature unit.")

    validate_temperature(value, unit)

    # Convert input into Celsius
    if unit == "C":
        celsius = value
    elif unit == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    # Convert Celsius into other units
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15

    return {
        "Celsius": round(celsius, 2),
        "Fahrenheit": round(fahrenheit, 2),
        "Kelvin": round(kelvin, 2)
    }


def load_history():
    """Load previous conversions from JSON file."""

    global conversion_history

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r") as file:
                conversion_history = json.load(file)

            if not isinstance(conversion_history, list):
                conversion_history = []

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not load previous history.")
            conversion_history = []


def save_history():
    """Save conversion history permanently."""

    with open(HISTORY_FILE, "w") as file:
        json.dump(conversion_history, file, indent=4)


def display_menu():
    print("\n" + "=" * 45)
    print("       SMART TEMPERATURE CONVERTER")
    print("          PRODIGY INFOTECH")
    print("=" * 45)

    print("\nSelect Temperature Unit:")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")
    print("4. View Conversion History")
    print("5. Exit")

    print("=" * 45)


def show_history():
    """Display previous conversion records."""

    print("\n" + "=" * 65)
    print("                  CONVERSION HISTORY")
    print("=" * 65)

    if not conversion_history:
        print("No conversion history available.")
        return

    print(
        f"{'No.':<5}{'Input':<15}"
        f"{'Celsius':<15}{'Fahrenheit':<15}{'Kelvin':<15}"
    )
    print("-" * 65)

    for index, record in enumerate(conversion_history, start=1):
        results = record["results"]

        print(
            f"{index:<5}"
            f"{str(record['input']) + ' ' + record['unit']:<15}"
            f"{results['Celsius']:<15}"
            f"{results['Fahrenheit']:<15}"
            f"{results['Kelvin']:<15}"
        )

    print("=" * 65)


def main():
    # Load saved history when program starts
    load_history()

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-5): ").strip()

        units = {
            "1": "C",
            "2": "F",
            "3": "K"
        }

        if choice in units:
            try:
                temperature = float(
                    input(f"Enter temperature in {units[choice]}: ")
                )

                results = convert_temperature(
                    temperature, units[choice]
                )

                print("\n" + "-" * 45)
                print("          CONVERSION RESULTS")
                print("-" * 45)

                for name, value in results.items():
                    print(f"{name:<15}: {value}")

                print("-" * 45)

                # Add conversion to history
                conversion_history.append({
                    "input": temperature,
                    "unit": units[choice],
                    "results": results
                })

                # Save history permanently
                save_history()

                print("Conversion completed successfully!")
                print("History saved successfully!")

            except ValueError as error:
                print(f"Error: {error}")

            except OSError:
                print("Error: Unable to save conversion history.")

        elif choice == "4":
            show_history()

        elif choice == "5":
            print("\nThank you for using Smart Temperature Converter!")
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
            