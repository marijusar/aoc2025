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

print("here")


def apply_buttons(m: ButtonMap) -> int:
    print("here")
    l = list(m.values())
    n = len(l)
    unique: set[int] = set()

    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                ans = int(l[k](l[j](l[i]("0"))))
                print(ans)
                unique.add(ans)

    return sum(unique)


print(apply_buttons(buttons))
