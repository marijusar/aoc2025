import sys


file = sys.argv[1]

colors = "roygbv"


from collections import defaultdict


def check_prefix(s: str, prefix: str) -> bool:
    padding = len(prefix) - (len(s) % len(prefix))
    # print(len(s), len(prefix), padding, prefix[-padding:])

    if padding:
        s = s + prefix[-padding:]

    # print(
    #     padding, s, prefix, len(prefix) - padding, prefix[(len(prefix) - padding) - 1 :]
    # )
    repeats = len(s) / len(prefix)

    # print(s, prefix, padding)

    # if s.count(prefix) == repeats:
    #     print(s, prefix, repeats)

    return s.count(prefix) == repeats


print(check_prefix("ovyvoovy", "ovyvo"))


def backtrack(i: int, acc: str, arr: list[str]) -> None:
    if i == len(acc):
        arr.append(acc)
        return None

    if acc[i] != "?":
        return backtrack(i + 1, acc, arr)

    for c in colors:
        backtrack(i + 1, acc[:i] + c + acc[i + 1 :], arr)

    return None


def get_prefix_no_compute(line: str) -> int:
    chars = set(line)

    if len(chars) == 1:
        return 1

    char_indexes: defaultdict[str, list[int]] = defaultdict(list)

    for i, ch in enumerate(line):
        if ch == "?":
            continue
        char_indexes[ch].append(i)

    step = 1

    print(char_indexes)

    while step < len(line):
        taken: set[int] = set()
        valid = True
        for ch in char_indexes.keys():
            start = char_indexes[ch][0]

            if not valid:
                break

            for j in range(start, len(line), step):
                if (line[j] != ch and line[j] != "?") or j in taken:
                    valid = False
                    break

                taken.add(j)

        if valid:
            return step
        step += 1

    return len(line)


# with open(file) as f:
#     lines = [x.strip() for x in f.readlines()]
#     part_one = 0
#
#     for line in lines:
#         solution = get_prefix_no_compute(line)
#         part_one += solution
#
#     print(f"Part one: {part_one}")
#
#     part_two = get_prefix_no_compute("".join(lines))
#
#     print(f"Part two: {part_two}")

print(get_prefix_no_compute("rr?b"))
