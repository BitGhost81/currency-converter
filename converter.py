import requests
import csv

class InvalidCurrencyError(Exception):
    """Custom exception for unsupported currency codes."""
    pass


class CurrencyConverter:
    """A simple currency converter using an online API."""

    def __init__(self):
        # underscore means "this is internal"
        self._api_url = "https://api.exchangerate-api.com/v4/latest/"

    def convert(self, from_currency, to_currency, amount):
        """
        Convert amount from one currency to another.
        Uses API + includes error handling + logs to CSV.
        """
        try:
            # Call the API
            response = requests.get(self._api_url + from_currency)
            data = response.json()

            # Check if target currency exists
            if to_currency not in data["rates"]:
                raise InvalidCurrencyError("Invalid currency code!")

            # Extract the rate
            rate = data["rates"][to_currency]

            # Perform conversion
            result = amount * rate

        except InvalidCurrencyError as ice:
            print("Error:", ice)
            return None

        except Exception as e:
            # Handles network errors / invalid inputs
            print("General Error:", e)
            return None

        else:
            # This block runs ONLY if no error happens
            print("Conversion successful!")

            # Save to CSV log file
            with open("conversion_log.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([from_currency, to_currency, amount, round(result, 2)])

            return result

        finally:
            # This ALWAYS runs
            print("Task completed.\n")


    def show_history(self):
        """Simple optional feature: View previous conversions."""
        try:
            with open("conversion_log.csv", "r") as file:
                print("\n=== Conversion History ===")
                for row in file:
                    print(row.strip())
        except FileNotFoundError:
            print("No history found yet!")


if __name__ == "__main__":
    print("=== Simple Currency Converter ===")

    converter = CurrencyConverter()

    while True:
        print("\n1. Convert Currency")
        print("2. View Conversion History")
        print("3. Exit")

        choice = input("Choose option (1/2/3): ")

        if choice == "1":
            from_curr = input("Enter FROM currency (USD, EUR, INR): ").upper()
            to_curr = input("Enter TO currency: ").upper()
            amt = float(input("Enter amount: "))

            output = converter.convert(from_curr, to_curr, amt)

            if output is not None:
                print(f"Converted Amount: {output:.2f} {to_curr}")

        elif choice == "2":
            converter.show_history()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")
