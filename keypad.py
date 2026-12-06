
keys = {
    2: "abc",
    3: "def",
    4: "ghi",
    5: "jkl",
    6: "mno",
    7: "pqrs",
    8: "tuv",
    9: "wxyz"
}

phone = {}

for key, letters in keys.items():
    for i in range(len(letters)):
        phone[letters[i]] = str(key) * (i + 1)

phone[" "] = "0"

message = input()

result = []
total = 0
previous_key = ""

for ch in message:

    press = phone[ch]
    result.append(press)

    total += len(press)

    current_key = press[0]

    if ch != " " and previous_key == current_key:
        total += 2

    previous_key = current_key

print(" ".join(result))
print(total)
