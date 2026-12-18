#possible sol: create sdf/a* weighted node graph and assign each step a value for ho
class Distmapper:
    def __init__(self, start, maze):
        x, y = start
        self.routes = [(x, y, 0)]
        self.maze = maze
        self.maze[y][x] = 0
    # def next_step(self):
        
    
    def map_dist(self):
        while(self.routes):
            x, y, dist = self.routes.pop(0)
            
            scan = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
                    
            paths = [(x,y) for x, y in scan if isinstance(self.maze[y][x], str) and self.maze[y][x] != "#"]
            
            if not paths:
                continue
            
            for path in paths:
                self.maze[path[1]][path[0]] = dist + 1
                self.routes.append((path[0], path[1], dist + 1))
    
    def __str__(self):
        return "\n".join([" ".join([f"{el:02}" if el != "#" else " #" for el in row]) for row in self.maze]) + "\n"

class MultiPathfinder:
    def __init__(self, starts, ends, maze):
        self.ends = ends
        self.routes = []
        self.covered = set()
        self.how_many_robots = len(starts)
        self.covered.add(starts)
        self.routes.append((starts, 0))
        self.maze = maze
        self.current_min = len(maze) * len(maze[0])
        
    def next_pos(self, route, dx, dy):
        return tuple([(x + dx, y + dy) if maze[y + dy][x + dx] != "#" else (x, y) for x, y in route])
        
    def find_path(self):
        while(self.routes):
            route, dist = self.routes.pop(0)
            
            steps = [self.next_pos(route, dx, dy) for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]]
            # ordered_steps
            # for step in steps
            
            for step in steps:
                if dist >= self.current_min:
                    continue
                if step == self.ends:
                    # print(step, dist)
                    self.current_min = dist + 1
                    continue
                if step in self.covered:
                    continue
                self.routes.append((step, dist + 1))
                self.covered.add(step)
    



import sys
import time
input_file = "d10_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read()

mazes = [[list(row) for row in maze.split("\n")] for maze in input_data.split("\n\n")]
print(mazes)


mul = 1
timestamp = time.time()
start_time = timestamp
for maze in mazes:
    robots = tuple([(x, 1) for x in range(len(maze[1])) if maze[1][x] == "@"])
    shelters = tuple([(x, len(maze) - 2) for x in range(len(maze[-2])) if maze[-2][x] == "S"])
    
    for shelter in shelters:
        dm = Distmapper(shelter, maze)
        dm.map_dist()
    
    mpf = MultiPathfinder(robots, shelters, maze)
    mpf.find_path()
    mul *= mpf.current_min
    print(mul, "-", time.time() - timestamp)
    timestamp = time.time()

print(f"Final: {mul} -", time.time() - start_time)