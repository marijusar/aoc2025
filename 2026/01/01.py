from collections import Counter

with open("./input.txt") as f:
    lines = [int(line.strip()) for line in f.readlines()]
    c = Counter(lines)
    freq = [(v, k) for k, v in c.items()]
    freq.sort(reverse=True)

    print(f"Part one : {freq[0][1] * freq[1][1] * freq[2][1]}")
    print(f"Part two : {freq[-1][1] * freq[-2][1] * freq[-3][1]}")
