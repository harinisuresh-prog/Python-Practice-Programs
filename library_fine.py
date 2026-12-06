
n = int(input())

total = 0

for i in range(n):

    name = input()
    taken = int(input())
    returned = int(input())

    if returned < taken:
        print(name + ": INVALID")

    else:
        days = returned - taken

        if days <= 14:
            fine = 0

        elif days <= 21:
            fine = (days - 14) * 2

        else:
            fine = (7 * 2) + (days - 21) * 5

        if fine > 100:
            fine = 100

        print(name + ":", days, "days, fine", fine)

        total += fine

print("Collected:", total)
