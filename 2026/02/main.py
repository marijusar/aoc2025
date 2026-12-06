from collections import Counter
import sys


file = sys.argv[1]

s = "roygbv"


def get_diff(curr: int, next: int) -> int:
    if next - curr == 0:
        return len(s)
    elif next < curr:
        return len(s) - curr + next
    else:
        return next - curr


with open(file) as f:
    line = f.readline().strip()
    pos = 0
    ans = 0
    print(line)

    for char in line:
        print(char)
        idx = s.index(char)

        diff = get_diff(pos, idx)

        pos = idx
        ans += diff

    print(f"Part one: {ans}")


with open(file) as f:
    line = f.readline().strip()
    c = Counter(line)
    total = sum(c.values())
    curr = 0
    ans = 0

    while total:
        max = None
        for char in c.keys():
            if not c[char]:
                continue

            next = s.index(char)
            diff = get_diff(curr, next)

            if not max or max[1] < diff:
                max = (char, diff)
        if not max:
            break

        char, v = max

        c[char] -= 1

        curr = s.index(char)

        ans += v

        total -= 1

    print(f"Part two: {ans}")
