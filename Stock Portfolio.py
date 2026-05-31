# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 410,
    "GOOGL": 160,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===================================")
print("   Welcome to Stock Portfolio Tracker")
print("===================================\n")

print("Available Stock Menu:")
print("----------------------")
for stock, price in stock_prices.items():
    print(f"{stock}: {price}")
print("----------------------\n")

num_stocks = int(input("How many different stocks do you want to enter? "))

for _ in range(num_stocks):
    symbol = input("Enter stock symbol: ").strip().upper()
    quantity = int(input(f"Enter quantity for {symbol}: "))

    if symbol in stock_prices:
        price = stock_prices[symbol]
        value = price * quantity
        total_investment += value
        portfolio.append((symbol, quantity, price, value))
    else:
        print(f"Warning: {symbol} is not available in the price list.")

print("\n------ Portfolio Summary ------")
print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Value':<10}")

for symbol, quantity, price, value in portfolio:
    print(f"{symbol:<10}{quantity:<10}{price:<10}{value:<10}")

print(f"\nTotal Investment Value: {total_investment}")

save_option = input("Do you want to save the result to CSV? (yes/no): ").strip().lower()

if save_option == "yes":
    filename = "portfolio_result.csv"
    with open(filename, "w") as file:
        file.write("Stock,Quantity,Price_per_Share,Value\n")
        for symbol, quantity, price, value in portfolio:
            file.write(f"{symbol},{quantity},{price},{value}\n")
        file.write(f"Total,,, {total_investment}\n")
    print(f"Result saved to {filename}")