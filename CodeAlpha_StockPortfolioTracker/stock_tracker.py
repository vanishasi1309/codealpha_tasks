stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300,
    "GOOGLE": 200
}

total = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock = input(
        "\nEnter Stock Name (or EXIT): "
    ).upper()

    if stock == "EXIT":
        break

    if stock in stocks:

        quantity = int(
            input("Enter Quantity: ")
        )

        value = (
            stocks[stock]
            * quantity
        )

        total += value

        print(
            "Investment:",
            value
        )

    else:

        print(
            "Stock Not Available"
        )

print(
    "\nTotal Investment =",
    total
)

file = open(
    "portfolio.txt",
    "w"
)

file.write(
    f"Total Investment = {total}"
)

file.close()

print(
    "Saved in portfolio.txt"
)
