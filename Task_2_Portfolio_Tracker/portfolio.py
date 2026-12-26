
import csv
from datetime import datetime

# Store portfolio information
portfolio = {}

print("=" * 55)
print("          INVESTMENT PORTFOLIO TRACKER")
print("=" * 55)

# Get number of stocks
while True:
    try:
        n = int(input("\nHow many stocks do you want to track? "))
        if n > 0:
            break
        print("Enter a number greater than zero.")
    except ValueError:
        print("Please enter a valid number.")

# Collect stock details
for i in range(n):
    print(f"\nEnter details for Stock {i + 1}")

    ticker = input("Stock ticker symbol: ").strip().upper()

    if not ticker:
        print("Ticker cannot be empty. Try again.")
        continue

    if ticker in portfolio:
        print("This stock is already entered. Skipping.")
        continue

    while True:
        try:
            buy_price = float(input("Purchase price per share: "))
            quantity = int(input("Number of shares: "))
            current_price = float(input("Current price per share: "))

            if buy_price <= 0 or current_price <= 0 or quantity <= 0:
                print("All values must be greater than zero.")
                continue

            break
        except ValueError:
            print("Please enter valid numerical values.")

    # Store stock details in dictionary
    portfolio[ticker] = {
        "buy_price": buy_price,
        "quantity": quantity,
        "current_price": current_price
    }

# Calculate portfolio summary
total_invested = 0
total_market_value = 0

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("\n" + "=" * 85)
print("                     PORTFOLIO SUMMARY")
print("=" * 85)

print(
    f"{'Ticker':<12}"
    f"{'Buy Price':>12}"
    f"{'Quantity':>10}"
    f"{'Current':>12}"
    f"{'Value':>12}"
    f"{'Profit/Loss':>15}"
    f"{'Return %':>12}"
)

print("-" * 85)

# Open CSV file and write results
with open("portfolio_summary.csv", "w", newline="") as file:

    writer = csv.writer(file)

    # CSV headings
    writer.writerow([
        "Date",
        "Ticker",
        "Buy Price",
        "Quantity",
        "Current Price",
        "Invested Amount",
        "Market Value",
        "Profit/Loss",
        "Return Percentage"
    ])

    for ticker, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = details["current_price"]

        invested = buy_price * quantity
        market_value = current_price * quantity

        profit_loss = market_value - invested

        return_percent = (profit_loss / invested) * 100

        total_invested += invested
        total_market_value += market_value

        # Display stock information
        print(
            f"{ticker:<12}"
            f"{buy_price:>12.2f}"
            f"{quantity:>10}"
            f"{current_price:>12.2f}"
            f"{market_value:>12.2f}"
            f"{profit_loss:>15.2f}"
            f"{return_percent:>11.2f}%"
        )

        # Write stock information into CSV
        writer.writerow([
            timestamp,
            ticker,
            buy_price,
            quantity,
            current_price,
            invested,
            market_value,
            profit_loss,
            round(return_percent, 2)
        ])

    # Calculate overall portfolio performance
    total_profit_loss = total_market_value - total_invested

    total_return = (
        (total_profit_loss / total_invested) * 100
    )

    print("-" * 85)

    print(f"\nTotal Invested Amount : {total_invested:.2f}")
    print(f"Total Market Value    : {total_market_value:.2f}")
    print(f"Total Profit/Loss     : {total_profit_loss:.2f}")
    print(f"Overall Return        : {total_return:.2f}%")

    print("=" * 85)

    # Write overall portfolio totals into CSV
    writer.writerow([])
    writer.writerow([
        timestamp,
        "TOTAL",
        "",
        "",
        "",
        total_invested,
        total_market_value,
        total_profit_loss,
        round(total_return, 2)
    ])

print("\nPortfolio summary saved successfully!")
print("File generated: portfolio_summary.csv")
