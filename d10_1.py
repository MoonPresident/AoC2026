class Pathfinder:
    def __init__(self, start, maze):
        x, y = start
        self.routes = [(x, y, 0)]
        self.covered = set(start)
        self.maze = maze
        self.current_min = len(maze) * len(maze[0])
    # def next_step(self):
        
    
    def find_path(self):
        while(self.routes):
            x, y, dist = self.routes.pop(0)
            if dist >= self.current_min:
                continue
            
            scan = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            
            if "S" in [self.maze[y][x] for x, y in scan]:
                self.current_min = dist + 1
                continue
                    
            paths = [(x,y) for x, y in scan if self.maze[y][x] == "." and (x,y) not in self.covered]
            
            if not paths:
                continue
            
            for path in paths:
                self.routes.append((path[0], path[1], dist + 1))
                self.covered.add(path)
                
    



import sys
input_file = "d10_test.txt"
if len(sys.argv) > 1:
    input_file = sys.argv[1]
input_data = open("data/" + input_file).read()

mazes = [maze.split("\n") for maze in input_data.split("\n\n")]
print(mazes)

mul = 1
for maze in mazes:
    robots = [x for x in range(len(maze[1])) if maze[1][x] == "@"]
    print(maze)
    print(robots)
    count = 0
    for robot in robots:
        start = (robot, 1)
        pf = Pathfinder(start, maze)
        pf.find_path()
        print(pf.current_min)
        count += pf.current_min
    
    print(f"Total: {count}")
    mul *= count

print(f"Final: {mul}")