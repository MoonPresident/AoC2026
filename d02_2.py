from collections import Counter

#roygbv
#r->o->y->g->b->v->r = 1 each
#r->y->b->r == o->g->v->o = 2 each
#etc

stations = "roygbvroygbv"
dist_map = {stations[a] + stations[b]: (b - a) for a in range(0, 6) for b in range(a + 1, a + 7)}

route = open("d02_data.txt").read()
route = "r" + route
route = list(route)
# c = Counter(route.split(''))

precedence = "rvbgyo"
rank = {char: i for i, char in enumerate(precedence)}

route.sort(key=lambda station: [rank[c] for c in station])
print(route)
route = ''.join(route)
print(route)
print(sum(dist_map[route[i:i+2]] for i in range(len(route) - 1)))