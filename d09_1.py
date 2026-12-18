import sys
# input_file = "d09_test.txt"
input_file = "d09_test2.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input = open("data/" + input_file).read()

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

print_times = {
    "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13
}
factor = lambda x, y, trace: (1 + y + 1000 * x) * print_times[trace]

board = [list(row) for row in input.split("\n")]
resolved_board = [[template_wf.copy() for el in row] for row in input.split("\n")]

# print(resolved_board)
def place(x, y, new_trace):
    global resolved_board
    compat_list = compat_lists[new_trace]
    print(new_trace)
    if x > 0 and len(resolved_board[y][x - 1]) > 1:
        resolved_board[y][x-1] = list(filter(lambda x: x in compat_list[0], resolved_board[y][x-1]))
    if x < (len(resolved_board[y]) - 1) and len(resolved_board[y][x + 1]) > 1:
        resolved_board[y][x+1] = list(filter(lambda x: x in compat_list[2], resolved_board[y][x+1]))
    if y > 0 and len(resolved_board[y - 1][x]) > 1:
        resolved_board[y-1][x] = list(filter(lambda x: x in compat_list[1], resolved_board[y-1][x]))
    # try:
        # var = resolved_board[y + 1][x]
    # except:
        # print(x, y, resolved_board[y + 1])
        # exit()
    if y < (len(resolved_board) - 1) and len(resolved_board[y + 1][x]) > 1:
        resolved_board[y+1][x] = list(filter(lambda x: x in compat_list[3], resolved_board[y+1][x]))
    resolved_board[y][x] = new_trace
print()
for y in range(len(resolved_board)):
    print(resolved_board[y])
print()
resolved_board[0]  = [list(filter(lambda el: el in disconnect_above, trace)) for trace in resolved_board[0]]
resolved_board[-1] = [list(filter(lambda el: el in disconnect_below, trace)) for trace in resolved_board[-1]]
for y in range(len(board)):
    row = board[y]
    resolved_board[y][0]  = list(filter(lambda el: el in disconnect_left, resolved_board[y][0]))
    resolved_board[y][-1] = list(filter(lambda el: el in disconnect_right, resolved_board[y][-1]))
    for x in range(len(row)):
        if row[x] != ".":
            place(x, y, row[x])
            

changed = True
while changed:
    changed = False
    for y in range(len(resolved_board)):
        for x in range(len(resolved_board[y])):
            if isinstance(resolved_board[y][x], list) and len(resolved_board[y][x]) == 1:
                changed = True
                place(x, y, resolved_board[y][x][0])
  
for y in range(len(resolved_board)):
    print(resolved_board[y])

count = 0
for y in range(len(resolved_board)):
    for x in range(len(resolved_board[y])):
        if isinstance(resolved_board[y][x], str) and resolved_board[y][x] != "#":
            count += factor(x, y, resolved_board[y][x])
print(count)
# print(resolved_board)