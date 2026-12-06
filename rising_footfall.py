
n = int(input())
a = list(map(int, input().split()))

current = 1
start = 1

longest = 1
best_start = 1

for i in range(1, n):

    if a[i] > a[i - 1]:
        current += 1
    else:
        current = 1
        start = i + 1

    if current > longest:
        longest = current
        best_start = start

print(longest, best_start)

