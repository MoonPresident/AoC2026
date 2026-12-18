import sys
input_file = "d09_test.txt"
# input_file = "d09_test2.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_txt = open("data/" + input_file).read()

template_wf = ["|", "-", "F", "7", "L", "J"]

connect_below = ["7", "|", "F"]
connect_above = ["J", "|", "L"]
connect_left  = ["J", "7", "-"]
connect_right = ["L", "-", "F"]
disconnect_below = ["J", "-", "L"]
disconnect_above = ["F", "-", "7"]
disconnect_left  = ["F", "|", "L"]
disconnect_right = ["7", "|", "J"]
compat_lists = {
    "|": [disconnect_right, connect_below,    disconnect_left, connect_above],
    "-": [connect_right,    disconnect_below, connect_left,    disconnect_above], 
    "F": [disconnect_right, disconnect_below, connect_left,    connect_above], 
    "7": [connect_right,    disconnect_below, disconnect_left, connect_above], 
    "L": [disconnect_right, connect_below,    connect_left,    disconnect_above], 
    "J": [connect_right,    connect_below,    disconnect_left, disconnect_above],
    "#": [disconnect_right, disconnect_below, disconnect_left, disconnect_above]
}
directions = {
    "down": {
        "J": lambda x, y: (x - 1, y), 
        "|": lambda x, y: (x, y + 1), 
        "L": lambda x, y: (x + 1, y)
    },
    "up": {
        "7": lambda x, y: (x - 1, y), 
        "|": lambda x, y: (x, y - 1), 
        "F": lambda x, y: (x + 1, y)
    },
    "left": {
        "L": lambda x, y: (x, y - 1), 
        "-": lambda x, y: (x - 1, y), 
        "F": lambda x, y: (x, y + 1)
    },
    "right": {
        "J": lambda x, y: (x, y - 1), 
        "-": lambda x, y: (x + 1, y), 
        "7": lambda x, y: (x, y + 1)
    },
}

print_times = {
    "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13
}
factor = lambda x, y, trace: (1 + y + 1000 * x) * print_times[trace]
initial_board = [list(row) for row in input_txt.split("\n")]
resolved_board = [[template_wf.copy() for el in row] for row in input_txt.split("\n")]

def debug(*args):
    if False:
        print(*args)
        
class Board:
    def __init__(self):
        self.board = []
        self.width = 0
        self.height = 0
        
    def initialise(self, initial_board):
        self.board = [[template_wf.copy() for el in row] for row in initial_board]
        self.width = len(self.board[0])
        self.height = len(self.board)
        for x in range(self.width):
            self.filter(x, 0, disconnect_above)
            self.filter(x, self.height  - 1, disconnect_below)
        for y in range(self.height):
            self.filter(0, y, disconnect_left)
            self.filter(self.width - 1, y, disconnect_right)
        
        for y in range(self.height):
            for x in range(self.width):
                if initial_board[y][x] != ".":
                    self.place(x, y, initial_board[y][x])
                    if initial_board[y][x] == "#":
                        self.board[y][x] = "#"
        print(self)
  
    def place(self, x, y, new_trace):
        if isinstance(self.board[y][x], str):
            return True
        if len(self.board[y][x]) == 0:
            return False
        global compat_lists
        compat_list = compat_lists[new_trace]
        x_before = x - 1
        x_after = x + 1
        y_above  = y - 1
        y_below = y + 1
        if x > 0 and isinstance(self.board[y][x_before], list):
            self.filter(x_before, y, compat_list[0])
                
        if x < (self.width - 1) and isinstance(self.board[y][x_after], list):
            self.filter(x_after, y, compat_list[2])
                
        if y > 0 and isinstance(self.board[y_above][x], list):
            self.filter(x, y_above, compat_list[1])
                
        if y < (self.height - 1) and isinstance(self.board[y_below][x], list):
            self.filter(x, y_below, compat_list[3])
                
        self.board[y][x] = new_trace
        return True
    
    def filter(self, x, y, filter_list):
        self.board[y][x] = list(filter(lambda el: el in filter_list, self.board[y][x]))
    
    def print_time(self):
        count = 0
        for y in range(self.height):
            for x in range(self.width):
                if isinstance(self.board[y][x], str) and self.board[y][x] != "#":
                    count += factor(x, y, self.board[y][x])
        return count
    
    def copy(self):
        new_board = Board()
        new_board.width  = self.width
        new_board.height = self.height
        for row in self.board:
            new_row = []
            for col in row:
                new_row.append(col)
            new_board.board.append(new_row)
        return new_board
      
    def stack_solve(self, x, y):
        left_stack = []
        right_stack = []
        up_stack = []
        down_stack = []
        self.place(x, y, self.board[y][x][0])
        
        if x > 0:
            left_stack.append((x - 1, y))
        if x < (self.width - 1):
            right_stack.append((x + 1, y))
        if y > 0:
            up_stack.append((x, y - 1))
        if y < (self.height - 1):
            down_stack.append((x, y + 1))
        
        while left_stack or right_stack or up_stack or down_stack:
            print(sum([len(left_stack) + len(right_stack) + len(up_stack) + len(down_stack)]))
            while left_stack:
                x, y = left_stack.pop()
                if isinstance(self.board[y][x], list) and len(self.board[y][x]) == 1:
                    if not self.place(x, y, self.board[y][x][0]):
                        return False
                    if x > 0:
                        left_stack.append((x - 1, y))
                    if y > 0:
                        up_stack.append((x, y - 1))
                    if y < (self.height - 1):
                        down_stack.append((x, y + 1))
                    
            while right_stack:
                x, y = right_stack.pop()
                if isinstance(self.board[y][x], list) and len(self.board[y][x]) == 1:
                    if not self.place(x, y, self.board[y][x][0]):
                        return False
                    if x < (self.width - 1):
                        right_stack.append((x + 1, y))
                    if y > 0:
                        up_stack.append((x, y - 1))
                    if y < (self.height - 1):
                        down_stack.append((x, y + 1))
                    
            while up_stack:
                x, y = up_stack.pop()
                if isinstance(self.board[y][x], list) and len(self.board[y][x]) == 1:
                    if not self.place(x, y, self.board[y][x][0]):
                        return False
                    if x > 0:
                        left_stack.append((x - 1, y))
                    if x < (self.width - 1):
                        right_stack.append((x + 1, y))
                    if y > 0:
                        up_stack.append((x, y - 1))

                    
            while down_stack:
                x, y = down_stack.pop()
                if isinstance(self.board[y][x], list) and len(self.board[y][x]) == 1:
                    if not self.place(x, y, self.board[y][x][0]):
                        return False
                    if x > 0:
                        left_stack.append((x - 1, y))
                    if x < (self.width - 1):
                        right_stack.append((x + 1, y))
                    if y < (self.height - 1):
                        down_stack.append((x, y + 1))
        
        return True
    
    def solve(self):
        changed = True
        while changed:
            changed = False
            for y in range(self.height):
                for x in range(self.width):
                    
                    if len(self.board[y][x]) == 0:
                        return False
                    if isinstance(self.board[y][x], list) and len(self.board[y][x]) == 1:
                        changed = True
                        self.place(x, y, self.board[y][x][0])
                        # if not self.stack_solve(x, y):
                            # return False
        return True
    
    def check(self):
        next_x, next_y = (-1, -1)
        covered = [[False for el in row] for row in self.board]
        for y in range(self.height):
            for x in range(self.width):
                if self.board[y][x] == "#":
                    covered[y][x] = True
                else:
                    if next_x == -1:
                        next_x, next_y = (x, y)
                        covered[y][x] = True
        
        last_x, last_y = (next_x, next_y)
        trace = self.board[next_y][next_x]
        if trace in connect_right:
            next_x += 1
        elif trace in connect_left:
            next_x -= 1
        else:
            next_y += 1

        try:
            while not covered[next_y][next_x]:
                covered[next_y][next_x] = True
                trace = self.board[next_y][next_x]

                if next_y > last_y:
                    last_x, last_y = (next_x, next_y)
                    next_x, next_y = directions["down"][trace](next_x, next_y)
                elif next_y < last_y:
                    last_x, last_y = (next_x, next_y)
                    next_x, next_y = directions["up"][trace](next_x, next_y)
                elif next_x > last_x:
                    last_x, last_y = (next_x, next_y)
                    next_x, next_y = directions["right"][trace](next_x, next_y)
                elif next_x < last_x:
                    last_x, last_y = (next_x, next_y)
                    next_x, next_y = directions["left"][trace](next_x, next_y)
        except Exception as e:
            print(e)
            size = 5
            print("Try catch")
            print(next_x, next_y)
            for y in range(next_y - size // 2, next_y + size // 2 + 1):
                for x in range(next_x - size // 2, next_x + size // 2 + 1):
                    print(self.board[y][x], end="")
                print()
            exit()
        
        return sum([sum(row) for row in covered]) == self.width * self.height
        
    def square_filter(self):
        for y in range(self.height - 1):
            for x in range(self.width - 1):
                                            # ["|", "-", "F", "7", "L", "J"]
                if self.board[y][x] == "F" and self.board[y + 1][x] == "L":
                    self.filter(x + 1, y,     ["|", "-", "F", "L", "J"])
                    self.filter(x + 1, y + 1, ["|", "-", "F", "7", "L"])
                if self.board[y][x] == "F" and self.board[y][x + 1] == "7":
                    self.filter(x, y + 1,     ["|", "-", "F", "7", "J"])
                    self.filter(x + 1, y + 1, ["|", "-", "F", "7", "L"])
                if self.board[y + 1][x + 1] == "J" and self.board[y + 1][x] == "L":
                    self.filter(x, y,         ["|", "-", "7", "L", "J"])
                    self.filter(x + 1, y,     ["|", "-", "F", "L", "J"])
                if self.board[y + 1][x + 1] == "J" and self.board[y][x + 1] == "7":
                    self.filter(x, y,         ["|", "-", "7", "L", "J"])
                    self.filter(x, y + 1,     ["|", "-", "F", "7", "J"])
                    
    def deep_solve(self):
        boards = [self]
        while boards:
            self = boards.pop()
            # self.solve()
            # return self
            if not self.solve():
                continue
            self.square_filter()
            if not self.solve():
                continue
            print()
            print(self)
            print(sum([sum([sum([len(el) if isinstance(row, list) else 0]) for el in row]) for row in self.board]))
            finished = True
            for dof in range(2, 7):
                for y in range(self.height):
                    for x in range(self.width):
                        if len(self.board[y][x]) == dof:
                        # if len(self.board[y][x]) > 1:
                            finished = False
                            for el in self.board[y][x]:
                                boards.append(self.copy())
                                boards[-1].place(x, y, el)
                            break
                    if finished == False:
                        break
                if finished == False:
                    break

            if finished and self.check():
                return self
                
    def __str__(self):
        return "\n".join([",".join([s if isinstance(s, str) else str(len(s)) for s in row]) for row in self.board]) + "\n"
    

board = Board()
board.initialise(initial_board)
debug()
debug(board)
debug()
# board.solve()
final_board = board.deep_solve()
debug(board)

print(final_board.print_time())

# print(resolved_board)

#extra filters:
# F7 squares should be filtered out
# LJ