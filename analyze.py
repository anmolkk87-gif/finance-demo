import csv

prices = []
volumes = []

with open("prices.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        prices.append(float(row["close"]))
        volumes.append(float(row["volume"]))

average_price = sum(prices) / len(prices)
total_volume = sum(volumes)

returns = []
for i in range(1, len(prices)):
    change = (prices[i] - prices[i - 1]) / prices[i - 1]
    returns.append(change)

average_return = sum(returns) / len(returns)

print("days:", len(prices))
print("average price:", round(average_price, 2))
print("total volume:", total_volume)
print("average daily return:", round(average_return, 4))
