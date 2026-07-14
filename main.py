# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOG": 2800,
    "AMZN": 3500
}

portfolio = {}
total_investment = 0

print("Welcome to the Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

# User input loop
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available. Try again.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + quantity
    total_investment += stock_prices[stock] * quantity

# Display results
print("\nYour Portfolio Summary:")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * qty}")

print("Total Investment Value: $", total_investment)

# Optional: Save to file
save_choice = input("Do you want to save the result to a file? (yes/no): ").lower()
if save_choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary:\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares @ ${stock_prices[stock]} each = ${stock_prices[stock] * qty}\n")
        file.write(f"Total Investment Value: ${total_investment}\n")
    print("Portfolio saved to portfolio.txt")
