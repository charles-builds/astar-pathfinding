# A* Pathfinding Algorithm - Autonomous Navigation

## What This Project Does
This project implements the A* (A-Star) pathfinding algorithm 
to find the shortest path between two points while avoiding 
obstacles — the same technology used in self-driving cars 
for navigation.

## How It Works
1. A grid map is created representing a city/environment
2. Obstacles are placed randomly on the grid
3. A* algorithm searches for the shortest path
4. The result is visualized with colors:
   - 🔴 Red = Start position
   - 🔵 Blue = End destination  
   - ⬛ Black = Obstacles
   - 🔵 Light Blue = Explored areas
   - 🟢 Green = Shortest path found

## Result
![A* Pathfinding Result](astar_result.png)

## Technologies Used
- Python
- Matplotlib
- A* Algorithm
- Heapq (Priority Queue)

## Real World Application
This algorithm is used in:
- Self-driving cars (Tesla, Waymo)
- Warehouse robots (Amazon)
- Delivery drones
- Hospital robots
- Game AI navigation

## Key Statistics
- Grid Size: 20x20
- Path Length: 39 steps
- Nodes Explored: 371

## Connection to Autonomous Driving
This project directly relates to Module 5 of the 
MSc Autonomous Driving program at Coburg University:
- Navigation algorithms ✅
- Path planning ✅
- Obstacle avoidance ✅

