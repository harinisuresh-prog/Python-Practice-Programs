
n, b = map(int, input().split())
a = list(map(int, input().split()))

prefix = 0
count = 0
longest = 0

freq = {0: 1}
first = {0: 0}

for i in range(1, n + 1):

    prefix += a[i - 1]

    needed = prefix - b

    if needed in freq:
        count += freq[needed]

        length = i - first[needed]

        if length > longest:
            longest = length

    if prefix in freq:
        freq[prefix] += 1
    else:
        freq[prefix] = 1
        first[prefix] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)
