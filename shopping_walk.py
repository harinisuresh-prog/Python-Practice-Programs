
s = input().strip()

total_types = len(set(s))

seen = {}
left = 0

min_length = len(s) + 1
best_start = 0

for right in range(len(s)):

    ch = s[right]

    if ch in seen:
        seen[ch] += 1
    else:
        seen[ch] = 1

    while len(seen) == total_types:

        current_length = right - left + 1

        if current_length < min_length:
            min_length = current_length
            best_start = left

        left_char = s[left]
        seen[left_char] -= 1

        if seen[left_char] == 0:
            del seen[left_char]

        left += 1

print(min_length, best_start + 1)
print(s[best_start:best_start + min_length])
