import sys
import z3

file = sys.argv[1]


class Z3RealStorage:
    _store: dict[str, z3.ArithRef]

    def __init__(self):
        self._store = {}

    def get(self, name: str) -> z3.ArithRef:
        name = name.strip()
        if name not in self._store:
            self._store[name] = z3.Real(name)

        return self._store[name]


with open(file) as f:
    lines = [x.strip() for x in f.readlines()]
    eqs_x = []
    eqs_y = []

    storage = Z3RealStorage()

    for line in lines:
        if line.__contains__("is at"):
            node, coords = line.split("is at")
            x, y = [int(k) for k in coords.split(",")]
            eqs_x.append(storage.get(node) == x)

            eqs_y.append(storage.get(node) == y)

        elif line.__contains__("is between"):
            node, nodes = line.split("is between")
            a, b = [k for k in nodes.split("and")]
            eqs_x.append(storage.get(node) == (storage.get(a) + storage.get(b)) / 2)
            eqs_y.append(storage.get(node) == (storage.get(a) + storage.get(b)) / 2)
        else:
            node, rest = line.split("is")
            pos, target = rest.split("from")
            x, y = [
                int(x.strip()[1:]) if x.strip()[0] == "+" else -int(x.strip()[1:])
                for x in pos.split(",")
            ]

            eqs_x.append(storage.get(node) == storage.get(target) + x)
            eqs_y.append(storage.get(node) == storage.get(target) + y)

    solver_x = z3.Solver()
    solver_y = z3.Solver()

    for x in eqs_x:
        solver_x.add(x)

    for y in eqs_y:
        solver_y.add(y)

    solver_x.check()
    solver_y.check()

    model_x = solver_x.model()
    model_y = solver_y.model()

    print(
        f"part one: {model_x.eval(storage.get("SHOVEL"))} {model_y.eval(storage.get("SHOVEL"))}"
    )

    print(
        f"part two: {model_x.eval(storage.get("X"))} {model_y.eval(storage.get("X"))}"
    )
