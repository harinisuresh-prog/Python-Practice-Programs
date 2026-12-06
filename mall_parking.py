
n = int(input())

inside = {}
collected = 0

for i in range(n):
    action, car, time = input().split()

    hours, minutes = map(int, time.split(":"))
    current_time = hours * 60 + minutes

    if action == "IN":

        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = current_time

    elif action == "OUT":

        if car not in inside:
            print(car, "NOT FOUND")
        else:
            entry_time = inside[car]
            stay = current_time - entry_time

            if stay <= 60:
                fee = 20
            else:
                extra_hours = (stay - 60 + 59) // 60
                fee = 20 + extra_hours * 10

            print(f"{car} paid {fee} for {stay} min")

            collected += fee
            del inside[car]

print("Still inside:", len(inside))
print("Collected:", collected)
