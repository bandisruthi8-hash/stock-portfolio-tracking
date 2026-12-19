
# Stock Portfolio Tracker

# Define stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 200
}

portfolio = []
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

# Get number of stocks
n = int(input("How many stocks do you want to add? "))

# Get stock details
for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        portfolio.append([stock_name, quantity, price, investment])

        print("Stock added successfully!")
    else:
        print("Stock not available!")

# Display portfolio
print("\n----- YOUR STOCK PORTFOLIO -----")

for stock in portfolio:
    print("Stock:", stock[0])
    print("Quantity:", stock[1])
    print("Price:", stock[2])
    print("Investment:", stock[3])
    print("--------------------")

print("Total Investment:", total_investment)

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")

    for stock in portfolio:
        file.write(
            f"{stock[0]} - Quantity: {stock[1]}, "
            f"Price: {stock[2]}, Investment: {stock[3]}\n"
        )

    file.write(f"\nTotal Investment: {total_investment}")

print("\nPortfolio saved successfully!")
