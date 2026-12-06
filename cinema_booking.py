
r, s = map(int, input().split())
n = int(input())

seats = []

for i in range(r):
    seats.append(["."] * s)

for _ in range(n):
    command = input().split()

    if command[0] == "BOOK":
        row = ord(command[1]) - 65
        start = int(command[2]) - 1
        count = int(command[3])

        end = start + count

        if row < 0 or row >= r or start < 0 or end > s:
            print("FAILED")

        elif all(seats[row][j] == "." for j in range(start, end)):
            for j in range(start, end):
                seats[row][j] = "X"

            print(f"BOOKED {command[1]}{start + 1} to {command[1]}{end}")

        else:
            print("FAILED")

    elif command[0] == "BEST":
        count = int(command[1])
        booked = False

        for i in range(r):
            for j in range(s - count + 1):

                if all(seats[i][k] == "." for k in range(j, j + count)):

                    for k in range(j, j + count):
                        seats[i][k] = "X"

                    row_name = chr(65 + i)

                    print(f"BEST {row_name}{j + 1} to {row_name}{j + count}")

                    booked = True
                    break

            if booked:
                break

        if not booked:
            print("HOUSEFULL")

for i in range(r):
    print(chr(65 + i), "".join(seats[i]))
