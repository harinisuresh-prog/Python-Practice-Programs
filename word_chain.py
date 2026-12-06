
p = int(input())
n = int(input())

words = input().split()

used = {}
longest = words[0]

previous = ""
lost = False

for i in range(n):

    word = words[i]
    w = word.lower()

    player = (i % p) + 1
    turn = i + 1

    if len(w) < 3:
        print("Player", player, "loses at turn", turn, ": TOO SHORT")
        lost = True
        break

    if i > 0 and w[0] != previous[-1]:
        print("Player", player, "loses at turn", turn, ": WRONG START")
        lost = True
        break

    if w in used:
        print("Player", player, "loses at turn", turn, ": REPEATED")
        lost = True
        break

    used[w] = True
    previous = w

    if len(word) > len(longest):
        longest = word

if not lost:
    print("No one lost.")
    print("Longest word:", longest)
