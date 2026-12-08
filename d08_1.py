
# #Test
seed = "abcde"
pstart = 60
plen = 8

if True:
    pstart = 100000000000000 + pstart

# #data
# seed = "cnksbfmp"
# pstart = 1315
# plen = 16

need = pstart + plen + 1


i = 0
while len(seed) < need:
    print(seed[i:i + i + 1])
    seed = seed + (seed[i:i + i + 1])[::-1]
    i += 1

print(seed)
print("P:", seed[pstart - 1: pstart+plen - 1])
