import sys


file = sys.argv[1]

colors = "roygbv"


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


with open(file) as f:
    lines = [x.strip() for x in f.readlines()]
    INF = 10**10
    ans = 0

    for line in lines:
        arr: list[str] = []
        min_prefix = INF

        backtrack(0, line, arr)

        for item in arr:
            for i in range(len(item)):
                # if item == "ovyvoovy":
                # print(item == "ovyvoovy", item[: i + 1])
                if check_prefix(item, item[: i + 1]):
                    # print(item, item[: i + 1])
                    min_prefix = min(min_prefix, i + 1)

        # print(arr, min_prefix)
        print(line, min_prefix)
        ans += min_prefix

    print(ans)
