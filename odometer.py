
t = int(input())

for _ in range(t):
    num = int(input())

    distance = 0

    while True:
        distance += 1

        next_num = (num + distance) % 1000000

        s = str(next_num).zfill(6)

        left = 0
        right = 5
        palindrome = True

        while left < right:
            if s[left] != s[right]:
                palindrome = False
                break

            left += 1
            right -= 1

        if palindrome:
            print(s, distance)
            break
