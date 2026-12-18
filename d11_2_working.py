import sys
import time
input_file = "d11_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read().split("\n")


def merge(self, other):
    self[0] = min(self[0], other[0])
    self[1] = max(self[1], other[1])
    
def overlap(self, other):
    if self[1] < other[0] - 1 or other[1] < self[0] - 1:
        return False
    return True

def add(sol, k1):
    sol[0] -= k1
    sol[1] -= k1
    
def sub(sol, k1):
    temp = sol[0]
    sol[0] = k1 - sol[1]
    sol[1] = k1 - temp

import tracemalloc
tracemalloc.start()
def stamp(pref, timestamp):
    # print(pref, time.time() - timestamp)
    return time.time()
# def factorise_commands(commands):
    # new_commands = []
    # coefficient = 1
    # constant = 0
    # #a0 = 2026
    # #a1 = a_0 + b, a0 = a1 - b
    # #a2 = c - a1,  a0 = c - a2 + b = d - a2 
    # #a3 = a2 + b,  a0 = d - a3 + e = g - a3
    
    # while commands:
        # command = commands.pop()
        # print("Factorising:", command)
        # tokens = row.split(" ") #acc,=,acc|k,+|-,k|acc,if|,acc|,<|>|,k
        # if len(tokens <
def main():
    
    sols = [[2026, 2026]]
    counter = 0
    timestamp = time.time()
    iters = 0
    for row in input_data[::-1]:
        _, process = row.split(" = ", 1)
        sections = process.split(" if acc ")
        a, op, b = sections[0].split(" ")
        func = add if op == "+" else sub
        k1 = int(b) if op == "+" else int(a)
        
        if len(sections) > 1:
            condition, val = sections[1].split(" ")
            val = int(val)
            k2 = k1 - val if op == "-" else val + k1
            # print(op, k1, k2, val)
            #throw this out and just cap the top and bottom of both lists.
            for sol in sols:
                if sol[0] > val or sol[1] < val:
                    continue
                if sol[0] == sol[1]:
                    break
                if val != sol[0]:
                    sols.append([sol[0], val - 1])
                if val != sol[1]:
                    sols.append([val + 1, sol[1]])
                sols.append([val, val])
                sols.pop(sols.index(sol))
                break
            for sol in sols:
                if sol[0] > k2 or sol[1] < k2:
                    continue
                if sol[0] == sol[1]:
                    break
                if k2 != sol[0]:
                    sols.append([sol[0], k2 - 1])
                if val != sol[1]:
                    sols.append([k2 + 1, sol[1]])
                sols.append([k2, k2])
                sols.pop(sols.index(sol))
                break
            

            if condition == ">":
                if op == "+":
                    new_sols = list((sol.copy() for sol in sols if sol[0] > k2)) #k2 = comp + b, acc2 = acc1 + b if acc1 > comp -> if acc2 - b > comp -> if acc2 > comp + b
                if op == "-":
                    new_sols = list((sol.copy() for sol in sols if sol[0] < k2)) #k2 = a - comp, acc2 = a - acc1 if acc1 > comp -> if a - acc2 > comp -> if acc2 < a - comp
                sols = list((sol for sol in sols if sol[1] <= val))

            if condition == "<":
                if op == "+":
                    new_sols = list((sol.copy() for sol in sols if sol[1] < k2))
                if op == "-":
                    new_sols = list((sol.copy() for sol in sols if sol[1] > k2))
                sols = list((sol for sol in sols if sol[0] >= val))
            timestamp = stamp("news ", timestamp)
            for sol in new_sols:
                func(sol, k1)
            if not sols:
                sols = new_sols
            elif new_sols and new_sols[-1][1] < sols[0][0]:
                new_sols.extend(sols)
                sols = new_sols
            elif new_sols:
                sols.extend(new_sols)
                
                sols.sort()
            # sols.extend(new_sols)
            # sols.sort()
        else:
            for sol in sols:
                func(sol, k1)
            if op == "-":
                sols = sols[::-1]

        # print(f"{iters: >3}|{len(sols): >12}:", row, sols)

        i = 0
        for i in range(len(sols) - 1):
            if sols[i] == -1:
                continue
            for j in range(i + 1, len(sols)):
                if sols[j] == -1:
                    continue
                if overlap(sols[i], sols[j]):
                    merge(sols[i], sols[j])
                    sols[j] = -1
                    continue
                if sols[i][1] < sols[j][0] - 1:
                    break
                break
        print(f"{iters: >3}|{len(sols): >12}:", row)
        
        sols = [sol for sol in sols if sol != -1]
        timestamp = stamp("sort :", timestamp)
        iters += 1
    
    sols.sort()
    for i in range(len(sols) - 1):
        if sols[i] == -1:
            continue
        for j in range(i + 1, len(sols)):
            if sols[j] == -1:
                continue
            if sols[i][1] < sols[j][0] - 1:
                break
            if overlap(sols[i], sols[j]):
                merge(sols[i], sols[j])
                sols[j] = -1
            break
    # for i in range(len(sols)):
        # print(sols[i])
    sols = [sol for sol in sols if sol != -1]
    # print(sols)
    print("Count:", sum([(sol[1] - sol[0] + 1) for sol in sols]))
    
main()
# import profiling.tracing
# profiling.tracing.run("main()")

# should return 165945186121400