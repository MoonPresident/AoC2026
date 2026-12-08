from collections import Counter
from math import prod
print(prod(int(x[0]) for x in Counter(open("d.txt").read().split('\n')).most_common()[-3:]))

## 1 = 142554384
# import argparse
# from collections import defaultdict

# parser=argparse.ArgumentParser(prog = "AoC2026 Day 1")

# test_input = ""
# with open("d01_data.txt") as f:
# #with open("d01_test.txt") as f:
    # test_input = f.read()

# id_to_count = defaultdict(int)
# for el in test_input.split("\n"):
    # id_to_count[el] += 1

# answer = 1

# for i in range(3):
    # id = min(id_to_count, key=id_to_count.get)
    # del id_to_count[id] # pop works too
    # answer = answer * int(id)
    
# print(answer)
