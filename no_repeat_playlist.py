
n = int(input())
songs = input().split()

seen = {}
left = 0

longest = 0
best_start = 0

for right in range(n):

    song = songs[right].lower()

    if song in seen and seen[song] >= left:
        left = seen[song] + 1

    seen[song] = right

    current_length = right - left + 1

    if current_length > longest:
        longest = current_length
        best_start = left

print(longest)
print(*songs[best_start:best_start + longest])
