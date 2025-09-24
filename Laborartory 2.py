import heapq
import matplotlib.pyplot as plt


grid = [
    [0,0,1,0,0],
    [0,1,1,0,0],
    [0,0,0,1,0],
    [1,0,1,0,0],
    [1,0,0,0,0],
]

start = (0,0)  
goal = (4,4)   
rows, cols = len(grid), len(grid[0])
moves = [(0,1),(1,0),(-1,0),(0,-1)]  



def dijkstra(grid, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start, [start]))  #ga add start node 
    visited = set()

    while open_list:
        g, current, path = heapq.heappop(open_list) #ga pop nya ang lowest cost

        if current == goal:  
            return path

        if current in visited:
            continue
        visited.add(current)

        for dx,dy in moves:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0: #ga check if neighbor ba ang naa sa sulod sa cell og dili obstacle
                heapq.heappush(open_list, (g+1, (nx,ny), path+[(nx,ny)])) #i push nya ang neighbor sa qeue wth g+1, path+
    return None



def greedy_best_first(grid, start, goal):
    def heuristic(a, b): 
        return abs(a[0]-b[0]) + abs(a[1]-b[1])  #heuristics na may manhattan distance

    open_list = []
    heapq.heappush(open_list, (heuristic(start, goal), start, [start])) #priority qeue na may gamitan og heuristics
    visited = set()

    while open_list:
        h, current, path = heapq.heappop(open_list) #i pop nya ang node na lowest heuristic

        if current == goal:
            return path

        if current in visited:
            continue
        visited.add(current)

        for dx, dy in moves:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                heapq.heappush(open_list, (heuristic((nx,ny), goal), (nx,ny), path+[(nx,ny)])) #i add niya ang neighbors sa queue na heuristics cost lang
    return None



def astar(grid, start, goal):
    def heuristic(a, b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])  #Heuristics na may manhattan distance

    open_list = []
    heapq.heappush(open_list, (0+heuristic(start, goal), 0, start, [start])) #f, g + h
    visited = set()

    while open_list:
        f, g, current, path = heapq.heappop(open_list) #pop position na may gamay na total cost 

        if current == goal:
            return path

        if current in visited:
            continue
        visited.add(current)

        for dx, dy in moves:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                new_cost = g + 1
                heapq.heappush(open_list, (new_cost+heuristic((nx,ny), goal), new_cost, (nx,ny), path+[(nx,ny)])) #add neighbor na naay updated cost
    return None



d_path = dijkstra(grid, start, goal)
g_path = greedy_best_first(grid, start, goal)
a_path = astar(grid, start, goal)

print("Dijkstra path:", d_path)
print("Greedy Best-First path:", g_path)
print("A* path:", a_path)



def plot_grid(grid, paths, start, goal):
    fig, ax = plt.subplots()
    ax.set_xlim(-0.5, cols-0.5)
    ax.set_ylim(-0.5, rows-0.5)
    ax.set_xticks(range(cols))
    ax.set_yticks(range(rows))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.grid(True)

   
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                ax.add_patch(plt.Rectangle((c-0.5, rows-1-r-0.5),1,1,color='black'))

   
    colors = ['red','green','blue']
    labels = ['Dijkstra','Greedy BF','A*']
    for path,color,label in zip(paths, colors, labels):
        if path:
            xs = [c for r,c in path]
            ys = [rows-1-r for r,c in path]
            ax.plot(xs, ys, marker='o', color=color, label=f"{label} (steps={len(path)-1})")

   
    ax.plot(start[1], rows-1-start[0], marker='s', color='yellow', markersize=12, label='Start')
    ax.plot(goal[1], rows-1-goal[0], marker='s', color='purple', markersize=12, label='Goal')

    ax.legend()
    plt.show()


plot_grid(grid, [d_path, g_path, a_path], start, goal)



def plot_all_comparison(grid, paths, start, goal):
    titles = ["Dijkstra", "Greedy Best-First", "A*"]
    colors = ["red", "green", "blue"]

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    
    for ax, path, title, color in zip(axes, paths, titles, colors):
        ax.set_xlim(-0.5, cols-0.5)
        ax.set_ylim(-0.5, rows-0.5)
        ax.set_xticks(range(cols))
        ax.set_yticks(range(rows))
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        ax.grid(True)

       
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    ax.add_patch(plt.Rectangle((c-0.5, rows-1-r-0.5), 1, 1, color='black'))

        
        if path:
            xs = [c for r,c in path]
            ys = [rows-1-r for r,c in path]
            ax.plot(xs, ys, marker='o', color=color, label=f"{title} (steps={len(path)-1})")

      
        ax.plot(start[1], rows-1-start[0], marker='s', color='yellow', markersize=10)
        ax.plot(goal[1], rows-1-goal[0], marker='s', color='purple', markersize=10)

        ax.set_title(title)
        ax.legend()

    plt.tight_layout()
    plt.show()


plot_all_comparison(grid, [d_path, g_path, a_path], start, goal)