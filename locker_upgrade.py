
t = int(input())

for _ in range(t):

    code = input().strip()
    digits = list(code)

    i = len(digits) - 2

    # Step 1: Find the first digit from right
    # that is smaller than the next digit
    while i >= 0 and digits[i] >= digits[i + 1]:
        i -= 1

    if i == -1:
        print("NO UPGRADE")
        continue

    # Step 2: Find the smallest digit greater than digits[i]
    j = len(digits) - 1

    while digits[j] <= digits[i]:
        j -= 1

    # Step 3: Swap the digits
    digits[i], digits[j] = digits[j], digits[i]

    # Step 4: Reverse the remaining digits
    digits[i + 1:] = reversed(digits[i + 1:])

    new_code = "".join(digits)

    difference = int(new_code) - int(code)

    print(new_code, difference)
