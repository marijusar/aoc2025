from collections import defaultdict, deque
import sys
import numpy as np
import matplotlib.pyplot as plt



file = sys.argv[1]

with open(file) as f :
    lines = [x.strip() for x in f.readlines()]
    c : dict[str, tuple[int, int]] = {}

    relatives : dict[str, tuple[str, int, int]] = {}
    betweens  : dict[str, tuple[str, str]] = {}

    adj_list : defaultdict[str, list[str]] = defaultdict(list)
    in_degrees : defaultdict[str, int] =defaultdict(int)

    for line in lines : 
        if line.__contains__("is at") :
            node, coords = line.split("is at")
            x, y = coords.split(",")
            c[node.strip()] = (int(x), int(y))
            in_degrees[node.strip()] = 0
        elif line.__contains__("is between") :
            node, nodes = line.split("is between")
            a, b = nodes.split("and")
            node, a, b, = node.strip(), a.strip(), b.strip()
            betweens[node]=  (a, b)
            in_degrees[node] += 2
            adj_list[a].append(node)
            adj_list[b].append(node)
        else :
            node, rest = line.split("is")
            pos, target = rest.split("from")
            x, y = [int(x.strip()[1:]) if x.strip()[0] == "+" else -int(x.strip()[1:]) for x in pos.split(",")]
            node, target = node.strip(), target.strip()
            relatives[node] = (target.strip(), x, y)
            in_degrees[node] += 1
            adj_list[target].append(node)

    q : deque[str] = deque()

    for node in in_degrees.keys() :
        if in_degrees[node] == 0 :
            q.append(node)

    while q :
        node = q.popleft()

        if node not in c :
            if node in relatives :
                target, x1, y1 = relatives[node]
                x2, y2 = c[target]
                c[node] = x1 + x2 , y1 + y2
            elif node in betweens :
                n1, n2 = betweens[node]
                x1, y1 = c[n1]
                x2, y2 = c[n2]
                c[node] = (int((x1 + x2) / 2), int((y1 + y2) / 2))


        for nn in adj_list[node] :
            in_degrees[nn] -= 1

            if not in_degrees[nn] :
                q.append(nn)


    print([x for x in in_degrees.keys() if in_degrees[x] > 0])
    print(f"Part one : {c.get("SHOVEL")}")
    print(f"Part two : {c.get("X")}")




    # max_y = max([y for _, y in c.values()])
    # max_x = max(x for x, _ in c.values())
    #
    #
    # coords = set(c.values())
    #
    #
    # grid = np.zeros((10000, 10000), dtype=np.uint8) 
    #
    # for i in range(max_x) :
    #     for j in range(max_y) :
    #         if (i, j) in coords :
    #             grid[j, i] = 255
    #
    # Image.fromarray(grid).save("grid.png")
    #
    #
    # [print(x) for x in grid]

    
    



