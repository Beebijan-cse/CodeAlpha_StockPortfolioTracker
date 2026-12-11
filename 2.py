
import csv

# Predefined stock prices in Indian Rupees
STOCK_PRICES = {
    "TCS": 3500,
    "INFY": 1800,
    "WIPRO": 550,
    "RELIANCE": 1500,
    "HDFC": 1700
}

CSV_FILENAME = "portfolio_summary.csv"
portfolio = {}


def display_available_stocks():
    print("\nAVAILABLE STOCKS")
    print("-" * 40)
    print(f"{'Stock Name':<15}{'Price (INR)':>20}")
    print("-" * 40)

    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<15}₹{price:>19,.2f}")

    print("-" * 40)


def get_stock_symbol():
    while True:
        symbol = input("Enter stock name (or BACK to cancel): ").strip().upper()

        if symbol == "BACK":
            return None

        if symbol in STOCK_PRICES:
            return symbol

        print("Invalid stock name. Please select an available stock.")


def get_quantity(allow_zero=False):
    while True:
        value = input("Enter quantity (or BACK to cancel): ").strip()

        if value.upper() == "BACK":
            return None

        if not value.isdecimal():
            print("Please enter a valid whole number.")
            continue

        quantity = int(value)

        if quantity > 0 or (allow_zero and quantity == 0):
            return quantity

        print("Quantity must be greater than zero.")


def add_stock():
    display_available_stocks()
    symbol = get_stock_symbol()

    if symbol is None:
        return

    quantity = get_quantity()

    if quantity is None:
        return

    portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    print(f"\n{quantity} shares of {symbol} added successfully.")


def update_stock():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    display_portfolio()

    symbol = input("\nEnter stock name to update (or BACK to cancel): ").strip().upper()

    if symbol == "BACK":
        return

    if symbol not in portfolio:
        print("Stock not found in your portfolio.")
        return

    quantity = get_quantity(allow_zero=True)

    if quantity is None:
        return

    if quantity == 0:
        del portfolio[symbol]
        print(f"{symbol} removed because its quantity is zero.")
    else:
        portfolio[symbol] = quantity
        print(f"{symbol} quantity updated successfully.")


def remove_stock():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    display_portfolio()

    symbol = input("\nEnter stock name to remove (or BACK to cancel): ").strip().upper()

    if symbol == "BACK":
        return

    if symbol in portfolio:
        del portfolio[symbol]
        print(f"{symbol} removed successfully.")
    else:
        print("Stock not found in your portfolio.")


def get_portfolio_summary():
    summary = []
    total = 0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        investment_value = price * quantity
        total += investment_value

        summary.append({
            "Stock Name": symbol,
            "Price (INR)": price,
            "Quantity": quantity,
            "Investment Value (INR)": investment_value
        })

    return summary, total


def display_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    summary, total = get_portfolio_summary()

    print("\nYOUR STOCK PORTFOLIO")
    print("-" * 70)
    print(f"{'Stock':<12}{'Price (₹)':>15}{'Quantity':>12}{'Value (₹)':>25}")
    print("-" * 70)

    for stock in summary:
        print(
            f"{stock['Stock Name']:<12}"
            f"{stock['Price (INR)']:>15,.2f}"
            f"{stock['Quantity']:>12}"
            f"{stock['Investment Value (INR)']:>25,.2f}"
        )

    print("-" * 70)
    print(f"{'TOTAL INVESTMENT':<39}₹{total:>29,.2f}")
    print("-" * 70)


def save_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty. Add stocks before saving.")
        return

    summary, total = get_portfolio_summary()

    try:
        with open(CSV_FILENAME, "w", newline="", encoding="utf-8") as file:
            fieldnames = [
                "Stock Name",
                "Price (INR)",
                "Quantity",
                "Investment Value (INR)"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(summary)

            writer.writerow({
                "Stock Name": "TOTAL",
                "Investment Value (INR)": total
            })

        print(f"\nPortfolio saved successfully as '{CSV_FILENAME}'.")
    except OSError as error:
        print(f"\nUnable to save the file: {error}")


def display_menu():
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. View Available Stocks")
    print("2. Add Stock")
    print("3. Update Stock Quantity")
    print("4. Remove Stock")
    print("5. View Portfolio")
    print("6. Save Portfolio to CSV")
    print("7. Exit")
    print("=" * 35)


def main():
    print("Welcome to Stock Portfolio Tracker!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            display_available_stocks()
        elif choice == "2":
            add_stock()
        elif choice == "3":
            update_stock()
        elif choice == "4":
            remove_stock()
        elif choice == "5":
            display_portfolio()
        elif choice == "6":
            save_portfolio()
        elif choice == "7":
            print("\nThank you for using Stock Portfolio Tracker!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
