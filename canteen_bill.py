
codes = input().upper().split()

menu = {
    "T": ("Tea", 10),
    "C": ("Coffee", 15),
    "S": ("Samosa", 12),
    "V": ("Vada", 8),
    "P": ("Puff", 20)
}

count = {
    "T": 0,
    "C": 0,
    "S": 0,
    "V": 0,
    "P": 0
}

invalid = 0
total = 0

for code in codes:

    if code in menu:
        count[code] += 1
    else:
        invalid += 1

for code in menu:

    qty = count[code]

    if qty > 0:
        name, price = menu[code]
        amount = qty * price

        print(name, "x", qty, "=", amount)

        total += amount

print("Invalid codes:", invalid)
print("Total:", total)
