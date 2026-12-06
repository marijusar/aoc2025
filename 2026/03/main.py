import sys

file = sys.argv[1]

with open(file) as f:
    lines = [x.strip() for x in f.readlines()]
    coords: set[tuple[int, int]] = set()

    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[x][y] == "#":
                coords.add((x, y))

    squares = 0

    for x, y in coords:
        for y1 in range(y + 1, len(lines)):
            diff = y1 - y

            if (
                (x, y1) in coords
                and (x + diff, y) in coords
                and (x + diff, y + diff) in coords
            ):
                squares += 1

    print(f"Part one : {squares}")
    rot_squares = 0

    cs = list(coords)

    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            x1, y1 = cs[i]
            x2, y2 = cs[j]

            xc = (x1 + x2) / 2
            xd = (x2 - x1) / 2
            yc = (y1 + y2) / 2
            yd = (y2 - y1) / 2

            x3, y3 = xc - yd, yc + xd
            x4, y4 = xc + yd, yc - xd

            if (x3, y3) in coords and (x4, y4) in coords:
                rot_squares += 1

    print(f"Part two : {rot_squares // 2}")
