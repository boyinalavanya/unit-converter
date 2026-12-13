import math
def km_to_miles(km):
    return km * 0.621371
def miles_to_km(miles):
    return miles / 0.621371
def kg_to_pounds(kg):
    return kg * 2.20462
def pounds_to_kg(pounds):
    return pounds / 2.20462
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32
def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9
def get_number():
    while True:
        value = input("Enter a number: ").strip()
        try:
            number = float(value)
            if not math.isfinite(number):
                print("Please enter a valid number.")
                continue
            return number
        except ValueError:
            print("Invalid input! Enter numbers only.")
def main():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length Conversion")
        print("2. Weight Conversion")
        print("3. Temperature Conversion")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            print("\n1. Kilometers to Miles")
            print("2. Miles to Kilometers")
            option = input("Choose option (1-2): ").strip()

            if option == "1":
                value = get_number()
                print(f"Result: {km_to_miles(value):.2f} Miles")
            elif option == "2":
                value = get_number()
                print(f"Result: {miles_to_km(value):.2f} Kilometers")
            else:
                print("Invalid length option!")

        elif choice == "2":
            print("\n1. Kilograms to Pounds")
            print("2. Pounds to Kilograms")
            option = input("Choose option (1-2): ").strip()

            if option == "1":
                value = get_number()
                print(f"Result: {kg_to_pounds(value):.2f} Pounds")
            elif option == "2":
                value = get_number()
                print(f"Result: {pounds_to_kg(value):.2f} Kilograms")
            else:
                print("Invalid weight option!")

        elif choice == "3":
            print("\n1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            option = input("Choose option (1-2): ").strip()

            if option == "1":
                value = get_number()
                print(f"Result: {celsius_to_fahrenheit(value):.2f} Fahrenheit")
            elif option == "2":
                value = get_number()
                print(f"Result: {fahrenheit_to_celsius(value):.2f} Celsius")
            else:
                print("Invalid temperature option!")

        elif choice == "4":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid choice! Please select 1 to 4.")

if __name__ == "__main__":
    main()
        