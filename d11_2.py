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
            

            if condition == ">":
                if op == "+":
                    new_sols = list((sol.copy() for sol in sols if sol[1] > k2)) #k2 = comp + b, acc2 = acc1 + b if acc1 > comp -> if acc2 - b > comp -> if acc2 > comp + b
                    if new_sols and new_sols[0][0] <= k2:
                        new_sols[0][0] = k2 + 1
                if op == "-":
                    new_sols = list((sol.copy() for sol in sols[::-1] if sol[1] < k2)) #k2 = a - comp, acc2 = a - acc1 if acc1 > comp -> if a - acc2 > comp -> if acc2 < a - comp
                    if new_sols and new_sols[-1][1] >= k2:
                        new_sols[-1][1] = k2 - 1
                sols = list((sol for sol in sols if sol[0] <= val))
                if sols and sols[-1][1] > val:
                    sols[-1][1] = val
            if condition == "<":
                if op == "+":
                    new_sols = list((sol.copy() for sol in sols if sol[0] < k2))
                    if new_sols and new_sols[-1][1] >= k2:
                        new_sols[-1][1] = k2 - 1
                if op == "-":
                    new_sols = list((sol.copy() for sol in sols[::-1] if sol[0] > k2))
                    if new_sols and new_sols[0][0] <= k2:
                        new_sols[0][0] = k2 + 1
                sols = list((sol for sol in sols if sol[1] >= val))
                if sols and sols[0][0] < val:
                    sols[0][0] = val
            for sol in new_sols:
                func(sol, k1)
            timestamp = stamp("news ", timestamp)
            if not sols:
                sols = new_sols
            elif new_sols and new_sols[-1][1] < sols[0][0]:
                new_sols.extend(sols)
                sols = new_sols
            elif new_sols:
                print("merger")
                sols.extend(new_sols)
                sols.sort()
                i = 0
                upper_limit = len(sols)
                for i in range(upper_limit - 1):
                    if sols[i] == -1:
                        continue
                    for j in range(i + 1, upper_limit):
                        if sols[j] == -1:
                            continue
                        if overlap(sols[i], sols[j]):
                            merge(sols[i], sols[j])
                            sols[j] = -1
                            continue
                        if sols[i][1] < sols[j][0] - 1:
                            break
                        break
        else:
            for sol in sols:
                func(sol, k1)
            if op == "-":
                sols = sols[::-1]

        # print(f"{iters: >3}|{len(sols): >12}:", row, sols)
        
        print(f"{iters: >3}|{len(sols): >12}:", row)
        
        sols = [sol for sol in sols if sol != -1]
        timestamp = stamp("sort :", timestamp)
        iters += 1
    
    sols = [sol for sol in sols if sol != -1]
    # print(sols)
    output = sum([(sol[1] - sol[0] + 1) for sol in sols])
    print("Count:", output, "(correct)" if output == 165945186121400 else "(incorrect)")
    
# main()
# import profiling.tracing
# profiling.tracing.run("main()")
import profile
profile.run("main()")

# should return 165945186121400