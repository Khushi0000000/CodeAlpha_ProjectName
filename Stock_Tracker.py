stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300
}

total = 0

while True:
    name = input("Enter stock name (or done): ").upper()

    if name == "DONE":
        break

    qty = int(input("Enter quantity: "))

    if name in stocks:
        value = stocks[name] * qty
        total += value
        print(name, "value =", value)
    else:
        print("Stock not found")

print("Total Investment =", total)

with open("investment.txt","w") as file:
    file.write(str(total))