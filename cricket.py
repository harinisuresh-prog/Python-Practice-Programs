
balls = input().split()

total = 0
wickets = 0
over_runs = 0
legal = 0
over = 1

for ball in balls:

    if ball == "Wd" or ball == "Nb":
        total += 1
        over_runs += 1

    elif ball == "W":
        wickets += 1
        legal += 1

    else:
        runs = int(ball)
        total += runs
        over_runs += runs
        legal += 1

    if legal == 6:
        print("Over", over, ":", over_runs,
              "runs, Score", str(total) + "/" + str(wickets))

        over += 1
        over_runs = 0
        legal = 0

if legal > 0:
    print("Over", over, "(" + str(legal) + " balls):",
          over_runs, "runs, Score",
          str(total) + "/" + str(wickets))
