def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if not (1 <= amount <= 20):
        raise ValueError("amount must be from 1 to 20")
    return amount


def sell(stock, flower, amount):
    left = stock[flower]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[flower] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flower: amount'")
    flower, amount_text = line.split(":")
    flower = flower.strip().lower()
    amount = read_amount(amount_text)
    sell(stock, flower, amount)
    return flower, amount

stock = {"rose": 12, "tulip": 8, "lily": 6, "daisy": 10}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        flower, amount = handle_line(stock, sale)
        sold[flower] = sold.get(flower, 0) + amount
        accepted += 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown flower {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for flower, count in sold.items():
        print(f"  {flower}: {count}")

    best_flower = ""
    max_sold = -1
    for flower, count in sold.items():
        if count > max_sold:
            max_sold = count
            best_flower = flower
    print(f"Best seller: {best_flower} ({max_sold} flowers)")

zero_stock = []
for flower, left in stock.items():
    if left == 0:
        zero_stock.append(flower)

if len(zero_stock) > 0:
    print(f"Out of stock: {', '.join(zero_stock)}")
else:
    print("Out of stock: none")