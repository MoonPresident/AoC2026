# import

#roygbv
#r->o->y->g->b->v->r = 1 each
#r->y->b->r == o->g->v->o = 2 each
#etc

stations = "roygbvroygbv"
dist_map = {stations[a] + stations[b]: (b - a) for a in range(0, 6) for b in range(a + 1, a + 7)}
print(dist_map)

route = open("d02_data.txt").read()
route = "r" + route
print(route)
print(sum(dist_map[route[i:i+2]] for i in range(len(route) - 1)))