import matplotlib.pyplot as plt
import numpy as np
from heapq import heappush, heappop

# Grid size
ROWS, COLS = 20, 20

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, end):
    open_list = []
    heappush(open_list, (0, start))
    came_from = {}
    g_score = {start: 0}
    visited = []

    while open_list:
        _, current = heappop(open_list)
        visited.append(current)

        if current == end:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], visited

        for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            neighbor = (current[0]+dx, current[1]+dy)
            if (0 <= neighbor[0] < ROWS and
                0 <= neighbor[1] < COLS and
                grid[neighbor[0]][neighbor[1]] == 0):

                new_g = g_score[current] + 1
                if neighbor not in g_score or new_g < g_score[neighbor]:
                    g_score[neighbor] = new_g
                    f = new_g + heuristic(neighbor, end)
                    heappush(open_list, (f, neighbor))
                    came_from[neighbor] = current

    return [], visited

# Create grid (0=free, 1=obstacle)
grid = np.zeros((ROWS, COLS))

# Add obstacles
obstacles = [
    (3,3),(3,4),(3,5),(3,6),(3,7),
    (7,2),(7,3),(7,4),(7,5),(7,6),
    (5,10),(6,10),(7,10),(8,10),(9,10),
    (12,5),(12,6),(12,7),(12,8),(12,9),
    (15,12),(16,12),(17,12),(15,13),(15,14),
]
for r, c in obstacles:
    grid[r][c] = 1

# Start and end points
start = (0, 0)
end = (19, 19)

# Run A*
path, visited = astar(grid, start, end)

# Visualization
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_title('A* Pathfinding - Autonomous Navigation', 
             fontsize=14, fontweight='bold')

# Draw grid
display = np.zeros((ROWS, COLS, 3))

# White = free space
display[:,:] = [1, 1, 1]

# Black = obstacles
for r, c in obstacles:
    display[r][c] = [0, 0, 0]

# Light blue = visited nodes
for r, c in visited:
    if (r, c) not in [start, end]:
        display[r][c] = [0.7, 0.9, 1.0]

# Green = final path
for r, c in path:
    if (r, c) not in [start, end]:
        display[r][c] = [0, 0.8, 0]

# Red = start
display[start[0]][start[1]] = [1, 0, 0]

# Blue = end
display[end[0]][end[1]] = [0, 0, 1]

ax.imshow(display)
ax.grid(True, color='gray', linewidth=0.5)

# Labels
ax.text(start[1], start[0], 'S', ha='center', 
        va='center', color='white', fontweight='bold')
ax.text(end[1], end[0], 'E', ha='center', 
        va='center', color='white', fontweight='bold')

# Legend
from matplotlib.patches import Patch
legend = [
    Patch(color='red', label='Start'),
    Patch(color='blue', label='End'),
    Patch(color='black', label='Obstacle'),
    Patch(color=[0.7,0.9,1.0], label='Explored'),
    Patch(color='green', label='Shortest Path'),
]
ax.legend(handles=legend, loc='upper right')

print(f"Path found! Length: {len(path)} steps")
print(f"Nodes explored: {len(visited)}")

plt.tight_layout()
plt.savefig('astar_result.png')
plt.show()
print("Result saved as astar_result.png!")