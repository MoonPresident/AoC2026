import sys
input_file = "data/d04_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]

input = open(input_file).read().split('\n')

count = 0
for barcode in input:
    print("Barcode:", barcode)
    
    for i in range(1, len(barcode) + 1):
        if i == len(barcode):
            count += i
            break
        pattern = [barcode[j] for j in range(i)]
        k = 0
        success = 1
        for k in range(len(barcode)):
            if barcode[k] == "?":
                continue
            instruction = pattern[k % i]
            if instruction != barcode[k]:
                if instruction == "?":
                    pattern[k % i] = barcode[k]
                    continue
                success = 0
                break
        
        if success:
            print(f"  {i}")
            count += i
            break
print(count)