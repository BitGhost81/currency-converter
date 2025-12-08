import requests

class CurrencyConverter:
    def __init__(self):
        self.api_url = "https://api.exchangerate-api.com/v4/latest/"

    def convert(self, from_currency, to_currency, amount):
        try:
            response = requests.get(self.api_url + from_currency)
            data = response.json()

            rate = data["rates"][to_currency]
            result = amount * rate

            with open("conversion.log", "a") as file:
                file.write(f"{amount} {from_currency} -> {to_currency} = {result:.2f}\n")

            return result

        except Exception as e:
            print("Error:", e)
            return None


if __name__ == "__main__":
    print("=======Currency Converter Tool=======")

    from_curr = input("Enter FROM currency (ex: USD, EUR, INR): ").upper()
    to_curr = input("Enter TO currency (ex: USD, EUR, INR): ").upper()
    amt = float(input("Enter amount: "))

    converter = CurrencyConverter()
    output = converter.convert(from_curr, to_curr, amt)

    if output is not None:
        print(f"\nConverted Amount: {output:.2f} {to_curr}")