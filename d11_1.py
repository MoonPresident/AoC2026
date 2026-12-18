import sys
import time
input_file = "d11_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read().split("\n")

registers = {"acc": 2026}

for row in input_data:
    target, process = row.split(" = ", 1)
    print(registers[target])
    print()
    
    print(target, process)
    
    sections = process.split(" if acc ")
    if len(sections) > 1:
        condition, val = sections[1].split(" ")
        if condition == ">" and int(val) >= registers[target]:
            print(f"C:{val} <= {registers[target]}")
            continue
        if condition == "<" and int(val) <= registers[target]:
            print(f"C:{val} >= {registers[target]}")
            continue
    
    a, op, b = sections[0].split(" ")
    
    if op == "+":
        print(f"A:{registers[target]} + {b}")
        registers[target] += int(b)
    if op == "-":
        print(f"S:{a} - {registers[target]}")
        registers[target] = int(a) - registers[target]
        
print(registers[target])