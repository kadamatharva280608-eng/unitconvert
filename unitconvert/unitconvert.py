

# 1. DICTIONARY DATA STORE
# Conversion factors relative to a base unit for each category
CONVERSION_DATA = {
    "1": {
        "category": "Length",
        "base_unit": "m",
        "units": {
            "m": 1.0,        # Metres (base)
            "cm": 0.01,      # 1 cm = 0.01 m
            "km": 1000.0     # 1 km = 1000 m
        }
    },
    "2": {
        "category": "Weight",
        "base_unit": "g",
        "units": {
            "g": 1.0,        # Grams (base)
            "kg": 1000.0     # 1 kg = 1000 g
        }
    },
    "3": {
        "category": "Distance",
        "base_unit": "km",
        "units": {
            "km": 1.0,       # Kilometres (base)
            "miles": 1.60934 # 1 mile = 1.60934 km
        }
    }
}

# 2. CORE CONVERSION FUNCTION
def convert_unit(value, from_unit, to_unit, unit_dict):
    """
    Converts a numerical value from one unit to another using base-unit normalization.
    Formula: (value * factor_of_from_unit) / factor_of_to_unit
    """
    if from_unit not in unit_dict or to_unit not in unit_dict:
        return None  # Unsupported unit selection
    
    # Convert input to base unit, then to target unit
    value_in_base = value * unit_dict[from_unit]
    converted_value = value_in_base / unit_dict[to_unit]
    return converted_value

# 3. INPUT VALIDATION FUNCTION
def get_valid_number(prompt):
    """Ensures the user enters a valid numerical value."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Error: Invalid input! Please enter a numeric value.")

# 4. MENU DISPLAY FUNCTION
def display_menu():
    print("\n" + "="*40)
    print("   UNITCONVERT – ENGINEERING UTILITY")
    print("="*40)
    print("1. Length   (m, cm, km)")
    print("2. Weight   (g, kg)")
    print("3. Distance (km, miles)")
    print("4. Exit")
    print("="*40)

# 5. MAIN APPLICATION LOOP
def main():
    while True:
        display_menu()
        choice = input("Select a conversion category (1-4): ").strip()

        if choice == "4":
            print("\nExiting UNITCONVERT. Good luck with your calculations!")
            break

        # Validate category selection
        if choice not in CONVERSION_DATA:
            print("❌ Unsupported category selection! Please choose between 1 and 4.")
            continue

        selected_data = CONVERSION_DATA[choice]
        category_name = selected_data["category"]
        available_units = selected_data["units"]

        print(f"\n--- {category_name} Conversion ---")
        print(f"Supported units: {', '.join(available_units.keys())}")

        # Accept input value and units
        val = get_valid_number("Enter numerical value to convert: ")
        from_u = input("Convert FROM unit: ").strip().lower()
        to_u = input("Convert TO unit: ").strip().lower()

        # Perform conversion
        result = convert_unit(val, from_u, to_u, available_units)

        # Display result or handle unsupported unit
        if result is None:
            print(f"❌ Unsupported unit selection! Please use only: {', '.join(available_units.keys())}")
        else:
            print(f"\n✅ Result: {val} {from_u} = {result:.4f} {to_u}")

if __name__ == "__main__":
    main()