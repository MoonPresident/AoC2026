import sys
input_file = "d07_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read().split('\n')

if False:
    input_data = """A is at 0,0
    A is between SHOVEL and X
    SHOVEL is 10,10 from X""".split("\n")

print()
print("\n".join(input_data))
print()

class Matrix:
    def __init__(self):
        self.table = {}
        self.array = []
        self.eqs = []
    
    def add(self, eq):
        if not isinstance(eq, Equation):
            print(f"ERROR: INPUT NOT STRING ({v})")
        self.eqs.append(eq)
        for v in eq.lhs:    
            print(v)
            if v in self.table:
                continue
            self.table[v] = len(self.array)
            self.array.append(v)
        
    def solve(self):
        changed = True
        while changed:
            count = 0
            changed = False
            for i in range(len(self.eqs)):
                if len(self.eqs[i].lhs) != 1:
                    continue
                count += 1
                target = list(self.eqs[i].lhs)[0]
                
                if self.eqs[i].lhs[target] != 1:
                    self.eqs[i] = self.eqs[i] / self.eqs[i].lhs[target]
                
                for j in range(len(self.eqs)):
                    if i == j:
                        continue
                    if target not in self.eqs[j].lhs:
                        continue
                    changed = True
                    ratio = self.eqs[j].lhs[target] / self.eqs[i].lhs[target] #this should always be 1?
                    self.eqs[j] = self.eqs[j] - ratio * self.eqs[i]
        print(f"First pass done: solved {count}, unsolved {len(self.eqs) - count}")
        
        changed = True
        while changed:
            count = 0
            changed = False
            for i in range(len(self.eqs)):
                if len(self.eqs[i].lhs) < 1:
                    continue
                count += 1
                target = list(self.eqs[i].lhs)[0]
                
                if self.eqs[i].lhs[target] != 1:
                    self.eqs[i] = self.eqs[i] / self.eqs[i].lhs[target]
                
                for j in range(len(self.eqs)):
                    if i == j:
                        continue
                    if target not in self.eqs[j].lhs:
                        continue
                    changed = True
                    ratio = self.eqs[j].lhs[target] / self.eqs[i].lhs[target] #this should always be 1?
                    self.eqs[j] = self.eqs[j] - ratio * self.eqs[i]
                

                    
        
    def __str__(self):
        out = ["  " + "".join([f"{el: >8}" for el in self.array]) + "\n"]
        for eq in self.eqs:
            out.append("| " + "".join([f"{0: >8}" if el not in eq.lhs else f"{eq.lhs[el]: >8}" for el in self.table]) + " | " + f"{str(eq.rhs): >20}" + "\n")
        return "".join(out)

class Equation:
    def __init__(self, lhs, rhs):
        if not isinstance(lhs, dict):
            print(f"LHS NOT DICT: {lhs}")
        if not isinstance(rhs, complex):
            print(f"RHS NOT COMPLEX: {rhs}")
        self.lhs = lhs #dict
        self.rhs = rhs #always const
        
    def __str__(self):
        return " + ".join([f"{self.lhs[v]}{str(v)}" for v in self.lhs]) + " = " + str(self.rhs)
    
    def copy(self):
        return Equation(self.lhs.copy(), self.rhs)
        
    def __mul__(self, other):
        new_eq = self.copy()
        for key in new_eq.lhs:
            new_eq.lhs[key] *= other
        new_eq.rhs *= other
        return new_eq
    
    def __rmul__(self, other):
        return self.__mul__(other)
        
    def __add__(self, other):
        new_eq = self.copy()
        for el in other.lhs:
            if el not in new_eq.lhs:
                new_eq.lhs[el] = complex(0,0)
            new_eq.lhs[el] += other.lhs[el]
            if new_eq.lhs[el] == 0:
                del new_eq.lhs[el]
        new_eq.rhs += other.rhs
        return new_eq
        
    def __sub__(self, other):
        return self.__add__(-1 * other)
        
    def itruediv(self, other):
        return self.__mul__(1 / other)
        
    def __truediv__(self, other):
        return self.__mul__(1 / other)
        
        

def get_point(coords):
    a, b = coords.split(",")
    return complex(int(a), int(b))
    
mat = Matrix()
for row in input_data:
    a, rem = row.split(" is ")
    rem = rem.split(" ")
    eq = 0
    if "at" in rem:
        _, coords = rem
        point = get_point(coords)
        mat.add(Equation({a: 1}, point))
    if "from" in rem:
        coords, _, b = rem
        point = get_point(coords)
        mat.add(Equation({a: 1, b: -1}, point))
    if "between" in rem:
        _, b, _, c = rem
        mat.add(Equation({a: 2, b: -1, c: -1}, complex(0, 0)))

# print(mat)
mat.solve()

for eq in mat.eqs:
    if "SHOVEL" in eq.lhs:
        print(eq)
    if "X" in eq.lhs:
        print(eq)