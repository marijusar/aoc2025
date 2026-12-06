from collections import deque
from typing import Callable

type ButtonMap = dict[str, Callable[[str], str]]

buttons: ButtonMap = {
    "[9]": lambda x: x + "9" if x != "0" else "9",
    "[*9]": lambda x: str(int(x) * 9),
    "[/2]": lambda x: str(int(x) // 2),
    "[1->9]": lambda x: x.replace("1", "9"),
    "[oct]": lambda x: "{0:o}".format(int(x)),
    "[bksp]": lambda x: x[:-1] if len(x) > 1 else "0",
}

prod_buttons: ButtonMap = {
    "[3]": lambda x: x + "3" if x != "0" else "3",
    "[6]": lambda x: x + "6" if x != "0" else "6",
    "[*9]": lambda x: str(int(x) * 9),
    "[*7]": lambda x: str(int(x) * 7),
    "[/3]": lambda x: str(int(x) // 3),
    "[1->9]": lambda x: x.replace("1", "9"),
    "[0->9]": lambda x: x.replace("0", "9"),
    "[oct]": lambda x: "{0:o}".format(int(x)),
    "[bksp]": lambda x: x[:-1] if len(x) > 1 else "0",
}


def apply_buttons(m: ButtonMap) -> int:
    l = list(m.values())
    n = len(l)
    unique: set[int] = set()

    for i in range(n):
        for j in range(n):
            for k in range(n):
                ans = int(l[k](l[j](l[i]("0"))))
                unique.add(ans)

    return sum(list(unique))


def apply_buttons_inf(b: ButtonMap) -> int:
    nums: set[str] = set()
    fns = list(b.values())

    q: deque[str] = deque()

    q.append("0")

    while q:
        for _ in range(len(q)):
            item = q.popleft()

            if item in nums:
                continue

            nums.add(item)

            for f in fns:
                out = f(item)

                if len(out) > 4 or out in nums:
                    continue

                q.append(out)

    return sum([int(x) for x in nums])


print(apply_buttons(buttons))
print(apply_buttons(prod_buttons))
print(apply_buttons_inf(buttons))
print(apply_buttons_inf(prod_buttons))
