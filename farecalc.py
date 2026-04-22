
vehicle_rates = {
    'Economy': 10,
    'Premium': 18,
    'SUV'    : 25
}
PEAK_START      = 17
PEAK_END        = 20
SURGE_MULTIPLIER = 1.5

def calculate_fare(km, vehicle_type, hour):
    """
    Calculate the final ride fare based on:
    - km         : distance in kilometres
    - vehicle_type: 'Economy', 'Premium', or 'SUV'
    - hour       : hour of the day (0-23)

    Returns the final fare as a float.
    """
    if vehicle_type not in vehicle_rates:
        return None  
    rate_per_km = vehicle_rates[vehicle_type]

    base_fare = km * rate_per_km
    if PEAK_START <= hour <= PEAK_END:
        final_fare = base_fare * SURGE_MULTIPLIER
        is_surge   = True
    else:
        final_fare = base_fare
        is_surge   = False

    return final_fare, is_surge, base_fare


def print_receipt(km, vehicle_type, hour, final_fare, is_surge, base_fare):
    """Print a formatted price receipt to the console."""

    print("\n")
    print("=" * 42)
    print("        CityCab - Price Receipt  ")
    print("=" * 42)
    print(f"  Vehicle Type   : {vehicle_type}")
    print(f"  Distance       : {km} km")
    print(f"  Rate per km    : ₹{vehicle_rates[vehicle_type]}")
    print(f"  Base Fare      : ₹{base_fare:.2f}")

    if is_surge:
        print(f"  Surge Pricing  : YES (1.5x — Peak Hours)")
        print(f"  Surge Added    : ₹{final_fare - base_fare:.2f}")
    else:
        print(f"  Surge Pricing  : NO (Off-Peak Hours)")

    print("-" * 42)
    print(f"  TOTAL FARE     : ₹{final_fare:.2f}")
    print("=" * 42)
    print("  Thank you for riding with CityCab!")
    print("=" * 42)


def get_km_input():
    """Ask user for distance and validate it's a positive number."""
    while True:
        try:
            km = float(input("Enter distance (km): ").strip())
            if km <= 0:
                print("Distance must be greater than 0. Try again.")
            else:
                return km
        except ValueError:
            print(" Invalid input. Please enter a number.")


def get_vehicle_input():
    """Ask user for vehicle type and validate it's in our list."""
    print(f"Available vehicles: {', '.join(vehicle_rates.keys())}")
    while True:
        vehicle = input("Enter vehicle type: ").strip().capitalize()
        if vehicle.upper() == 'SUV':
            vehicle = 'SUV'
        if vehicle in vehicle_rates:
            return vehicle
        else:
            print(f" '{vehicle}' is not available. Choose from: {', '.join(vehicle_rates.keys())}")


def get_hour_input():
    """Ask user for the current hour (0-23) and validate it."""
    while True:
        try:
            hour = int(input("Enter current hour (0-23): ").strip())
            if 0 <= hour <= 23:
                return hour
            else:
                print(" Hour must be between 0 and 23.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    """Main program loop — keeps running until user exits."""

    print("=" * 42)
    print("     Welcome to CityCab FareCalc  ")
    print("=" * 42)

    while True:
        print("\n--- New Ride Estimate ---")
        km = get_km_input()
        vehicle_type = get_vehicle_input()
        hour = get_hour_input()

        result = calculate_fare(km, vehicle_type, hour)

        if result is None:
            print("Service not available for this vehicle type.")
        else:
            final_fare, is_surge, base_fare = result
            print_receipt(km, vehicle_type, hour, final_fare, is_surge, base_fare)

        again = input("\nCalculate another fare? (yes/no): ").strip().lower()
        if again != 'yes':
            print("\n Thank you for using CityCab FareCalc. Goodbye!")
            break


# Entry point
if __name__ == "__main__":
    main()
