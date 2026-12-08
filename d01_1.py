from collections import Counter
from math import prod
input = open("data/d01_data.txt").read().split('\n')
print(prod(int(x[0]) for x in Counter().most_common(3)))

## 2
# from collections import defaultdict


# test_input = ""
# with open("d01_data.txt") as f:
# #with open("d01_test.txt") as f:
    # test_input = f.read()


# id_to_count = defaultdict(int)
# for el in test_input.split("\n"):
    # id_to_count[el] += 1

# answer = 1

# for i in range(3):
    # id = max(id_to_count, key=id_to_count.get)
    # del id_to_count[id] # pop works too
    # answer = answer * int(id)
    
# print(answer)

## 1

# from collections import defaultdict

# test_input = ""
# with open("d01_data.txt") as f:
# #with open("d01_test.txt") as f:
    # test_input = f.read()
# ids = []
# counts = []

# for k, v in id_to_count.items():
    # ids.append(k)
    # counts.append(v)

# answer = 1

# for i in range(3):
    # index = counts.index(max(counts))
    # id = ids[index]
    # ids.pop(index)
    # counts.pop(index)
    # answer = answer * int(id)
    
# print(answer)
