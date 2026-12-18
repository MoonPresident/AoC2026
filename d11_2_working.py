import sys
import time
input_file = "d11_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read().split("\n")

iters = 0


class Range:
    def __init__(self, l, u):
        self.l = l
        self.u = u
    
    def __sub__(self, v):
        return Range(self.l - v, self.u - v)
        
    def __rsub__(self, v):
        return Range(v - self.u, v - self.l)
        
    def __lt__(self, other):
        if isinstance(other, int):
            return self.u < other
        return self.u < other.l
        
    def __le__(self, other):
        if isinstance(other, int):
            return self.u <= other
        return self.u <= other.l
        
    def __gt__(self, other):
        if isinstance(other, int):
            return self.u > other
        return self.u > other.l
        
    def __ge__(self, other):
        if isinstance(other, int):
            return self.u >= other
        return self.u >= other.l
        
    def __str__(self):
        return f"({self.l}, {self.u})"
        
    def overlap(self, other):
        if self.l >= other.l and self.l <= other.u:
            return True
        if self.u >= other.l and self.u <= other.u:
            return True
        if self.l - other.u == 1 or other.l - self.u == 1:
            return True
        return False
    
    def merge(self, other):
        self.l = min(self.l, other.l)
        self.u = max(self.u, other.u)
        
    def size(self):
        return 1 + self.u - self.l

# class 
# class RTree:
    # def __init__(self):
        # self.

def merge_sols_grad(l, r):
    print("start merge", len(l), len(r))
    if len(r) > len(l):
        temp = r
        r = l
        l = temp
    
    l.sort()
    r.sort()
    
    new = []
    i = 0
    j = 0
    while i < len(l) and j < len(r):
        if l[i].overlap(r[i]):
            l[i].merge(r[j])
            j += 1
            continue
        i = 0
        if l[0] < r[0]:
            while l[i] < r[0]:
                i += 1
            
    print("sorted")

sols = [Range(2026, 2026)]
def merge_sols(l, r):
    print("start merge", len(l), len(r))
    if len(r) > len(l):
        temp = r
        r = l
        l = temp
    
    l.sort()
    r.sort()
    print("sorted")
    while r:
        curr = r.pop(0)
        # i = len(l) / 2
        # step = len(l) / 4
        # while step > 0 and i < len(l) and i < 0:
            # if curr.overlaps(l[i]):
                # l[i].merge(r)
                # curr = -1
                # break
            # elif curr < l[i]:
                # i += step
            # elif curr > l[i]:
                # i -= step
            # step /= 2
        for el in l:
            # if curr.u < el:
                # continue
            if el.overlap(curr):
                el.merge(curr)
                curr = -1
                break
            if curr.l > el:
                break
        if curr != -1:
            l.append(curr)
    # for i in range(len(new)):
        # print(new[i])
    # print(new)
    
    l.sort()
    i = 0
    while i < len(l) - 1:
        if l[i].overlap(l[i + 1]):
            l[i].merge(l.pop(i + 1))
            continue
        i += 1
    
        
            
    print("end merge", len(l), len(r))
    return l
    
counter = 0
for row in input_data[::-1]:
    print(f"{iters: >3}|{len(sols): >12}:", row)
    iters += 1
    _, process = row.split(" = ", 1)
    
    sections = process.split(" if acc ")
    a, op, b = sections[0].split(" ")
    if op == "+":
        new_sols = [sol - int(b) for sol in sols]
        # print(f"A:{registers[target]} + {b}")
    if op == "-":
        new_sols = [int(a) - sol for sol in sols]

    
    if len(sections) > 1:
        condition, val = sections[1].split(" ")
        #acc > v or acc < v
        val = int(val)
        for sol in sols:
            if sol.l <= val and sol.u >= val:
                if sol.l == sol.u:
                    break
                if condition == "<":
                    if sol.l == val:
                        break
                    split_point = val - 1
                if condition == ">":
                    if sol.u == val:
                        break
                    split_point = val
                splitee = sols.pop(sols.index(sol))
                sols.append(Range(sol.l, split_point))
                sols.append(Range(split_point + 1, sol.u))
                break
        # for k in range(len(sols)):
            # print("Row:", sols[k])
        # for k in range(len(new_sols)):
            # print("Row:", new_sols[k])

        if condition == ">":
            # new_sols = merge_sols([sol for sol in sols if sol <= val],  [sol for sol in new_sols if sol > val])
            # new_sols = merge_sols_grad([sol for sol in sols if sol <= val],  [sol for sol in new_sols if sol > val])
            sols = [sol for sol in sols if sol <= val] + [sol for sol in new_sols if sol > val]
        if condition == "<":
            # new_sols = merge_sols([sol for sol in sols if sol >= val],  [sol for sol in new_sols if sol < val])
            # new_sols = merge_sols_grad([sol for sol in sols if sol >= val],  [sol for sol in new_sols if sol < val])
            sols = [sol for sol in sols if sol >= val] +  [sol for sol in new_sols if sol < val]
    # print()
    else:
        sols = new_sols
    # for k in range(len(sols)):
        # print(sols[k])
    
    counter += 1
    if counter == 10:
        counter = 0
        sols.sort()
        i = 0
        j = len(sols) - 1
        while i < (len(sols) - 1):
            if sols[i] == -1:
                i += 1
                continue
            j = i + 1
            while j < len(sols):
                if sols[i].overlap(sols[j]):
                    sols[i].merge(sols[j])
                    sols[j] = -1
                elif sols[j] > sols[i]:
                    break
                j += 1
            i += 1
        
        sols = [sol for sol in sols if sol != -1]
                
                
    
# for i in range(len(sols)):
    # print(sols[i])
print(sum([sol.size() for sol in sols]))