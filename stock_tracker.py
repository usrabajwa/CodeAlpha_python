# Stock prices dictionary
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 200,
    "MSFT": 300
}

# User input
stock_name = input("Enter stock name: ").upper()

quantity = int(input("Enter quantity: "))

# Check if stock exists
if stock_name in stocks:

    # Get stock price
    price = stocks[stock_name]

    # Calculate total investment
    total = price * quantity

    print("\nStock:", stock_name)
    print("Price per share:", price)
    print("Quantity:", quantity)
    print("Total Investment:", total)

else:
    print("Stock not found!")