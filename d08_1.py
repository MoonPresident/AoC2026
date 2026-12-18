from math import floor, ceil, sqrt
# #Test
seed = "abcde"
pstart = 60
plen = 8



# #data
seed = "cnksbfmp"
pstart = 1315
plen = 16

if True:
    pstart = 100000000000000 + pstart

need = pstart + plen + 1

i = 1

# while len(seed) + i < need:
    # print((seed[:i])[::-1])
    # seed = seed[1:] + (seed[:i])[::-1]
    # print(seed)
    # i += 1
    # if i % 100 == 0:
        # print(i, len(seed))

# print(seed)
# print("P:", seed[pstart - i: pstart - i +plen])

# triangle = n * (n + 1) // 2
# 2 * triangle = n * n + n

indices = range(pstart, pstart + plen)
print(indices)

# for index in indices:
    # base = ceil(sqrt(index))
    # lt = (base * (base + 1)) // 2
    # ut = ((base + 1) * (base + 2)) // 2
    # while lt > index:
        # base -= 1
        # lt = (base * (base + 1)) // 2
        # ut = ((base + 1) * (base + 2)) // 2
    
    # while ut < index:
        # base += 1
        # lt = (base * (base + 1)) // 2
        # ut = ((base + 1) * (base + 2)) // 2
    
    # print(index, lt, ut, base)
    
    # next_index.append(n + ut - index)
    
    # return base + 1
    
def getIndex(index):
    if index == 1:
        return 1
    index = index
    base = ceil(sqrt(index))
    lt = (base * (base + 1)) // 2
    ut = ((base + 1) * (base + 2)) // 2
    while lt >= index:
        base -= 1
        lt = (base * (base + 1)) // 2
        ut = ((base + 1) * (base + 2)) // 2
        # print("a", base, lt, index)
        # break
    
    while ut < index:
        base += 1
        lt = (base * (base + 1)) // 2
        ut = ((base + 1) * (base + 2)) // 2
        # print("b", base, lt, index)
        # break
    
    return base + (ut - index) + 1

for index in range(1,21):
    print(index, getIndex(index))
    
letters = []
for index in range(pstart, plen + pstart):
    while index > len(seed):
        print(index, getIndex(index))
        index = getIndex(index - len(seed))
    letters.append(seed[index - 1])

print("".join(letters))