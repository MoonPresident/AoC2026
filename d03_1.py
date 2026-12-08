# from abs import math

#roygbv
#r->o->y->g->b->v->r = 1 each
#r->y->b->r == o->g->v->o = 2 each
#etc


tstring2="""#.#.#
.....
#.#.#
.....
#.#.#""".split('\n')

#input = open("data/d03_test.txt").read().split('\n')
input = open("data/d03_data.txt").read().split('\n')

map=[[i for i in range(len(line)) if line[i] == '#'] for line in input]

count = 0
for k in range(len(map)):
    row = map[k]
    pairs = [[row[i], row[j]] for i in range(len(row) - 1) for j in range(i + 1, len(row))]
    for tl, tr in pairs:
        diff = tr - tl
        if k + diff < len(map) and tr in map[k + diff] and tl in map[k + diff]:
            count += 1
print(map)
print("Result:", count)

for k in range(len(map) - 2):
    row = map[k]
    for i in range(len(row)):
        a, b = (row[i], k)
        print(a, b, "-", k)
        points = [[el, j] for j in range(k + 2, len(map)) for el in map[j] if abs(a - el) < (j - k)]
        print("POINTS:", points)
        for c, d in points:
            if d - b == 0 and c - a != 0:
                continue
            if (d + a - c - b) % 2 == 1:
                continue
            if (d - b) % 2 == 1 and c == a:
                continue
            # print(f"Points: {a}, {b} -> {c}, {d}")
            n = (d + a - c - b) // 2 
            # print(f"    n: {n}")
            
            if n > a:
                continue
            e, f = (c + n, b + n)
            g, h = (a - n, d - n)

            if f < len(map) and h < len(map) and e in map[f] and g in map[h]:
                print(f"  FOUND: {a}, {b} -> {c}, {d}")
                print("    e, f:", e, f)
                print("    g, h:", g, h)
                count += 1
        
print(map)
print("Result:", count)
# #.#    .#.
# ... -> #.#
# #.#    .#.

# #..#    .#..    ..#. 
# .... -\ ...# -\ #...
# .... -| #... -| ...#
# #..#    ..#.    .#..

# (x1, y1), (x2, y1), (x1, y2), (x2, y2)
# (x1, y1 + n), (x2 - n, y1), (x1 + 1, y2), (x2, y2 - n), where x2 - x1 == y2 - y1
# for x, y, grab next point. (x1, y1 + n), (x2 - n, y2) (x1 + 1, y2)

#for points a, grab and create all possible square shapes and check for them:
# [x,y], [x - v_off, y - h_off], [n - x, n - y], [n - x - v_off, n - y - h_off]
# at rot 
# for 1 to -2, grab, look at the rotation, i.e. n in means n down, means n back, and n up
# for 
# for n in range(len(a) / 2):
    # row = a[n]
    # rows = [n, n + offset, len(a) - n - 1, len(a) - n - offset - 1d
    # offset = n + 1
    # for i in range(offset, len(row) - offset):
        # rows = [n, n + i, len(a) - n - 1, len(a) - n - i - 1]
        # if a[n
        

# stations = "roygbvroygbv"
# dist_map = {stations[a] + stations[b]: (b - a) for a in range(0, 6) for b in range(a + 1, a + 7)}
# print(dist_map)

# route = open("d02_data.txt").read()
# route = "r" + route
# print(route)
# print(sum(dist_map[route[i:i+2]] for i in range(len(route) - 1)))