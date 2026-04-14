"""
A* Path Planning Algorithm Implementation
"""

import heapq
from typing import List, Tuple, Dict, Set, Optional
import numpy as np

class PathPlanner:
    """A* algorithm based path planner for grid navigation"""
    
    def __init__(self, grid: List[List[str]]):
        """
        Initialize path planner with grid
        
        Args:
            grid: 2D grid with obstacles
        """
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0]) if grid else 0
        
        # Directions: Up, Down, Left, Right, Diagonals
        self.directions = [
            (-1, 0),   # Up
            (1, 0),    # Down
            (0, -1),   # Left
            (0, 1),    # Right
            (-1, -1),  # Up-Left
            (-1, 1),   # Up-Right
            (1, -1),   # Down-Left
            (1, 1)     # Down-Right
        ]
        
        # Cost for diagonal moves (sqrt(2) ≈ 1.414)
        self.diagonal_cost = 1.414
        self.straight_cost = 1.0
    
    def is_valid(self, pos: Tuple[int, int]) -> bool:
        """
        Check if position is valid (within bounds and not obstacle)
        
        Args:
            pos: (row, col) position
        
        Returns:
            True if valid
        """
        row, col = pos
        if row < 0 or row >= self.height or col < 0 or col >= self.width:
            return False
        return self.grid[row][col] != 'X'
    
    def heuristic(self, pos: Tuple[int, int], goal: Tuple[int, int]) -> float:
        """
        Calculate heuristic (Euclidean distance)
        
        Args:
            pos: Current position
            goal: Goal position
        
        Returns:
            Heuristic value
        """
        return np.sqrt((pos[0] - goal[0])**2 + (pos[1] - goal[1])**2)
    
    def get_neighbors(self, pos: Tuple[int, int]) -> List[Tuple[Tuple[int, int], float]]:
        """
        Get valid neighboring positions with their movement costs
        
        Args:
            pos: Current position
        
        Returns:
            List of (neighbor_position, cost) tuples
        """
        neighbors = []
        row, col = pos
        
        for dr, dc in self.directions:
            new_pos = (row + dr, col + dc)
            
            if self.is_valid(new_pos):
                # Calculate cost based on movement type
                if abs(dr) + abs(dc) == 2:  # Diagonal move
                    cost = self.diagonal_cost
                else:  # Straight move
                    cost = self.straight_cost
                
                neighbors.append((new_pos, cost))
        
        return neighbors
    
    def find_path(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
        """
        Find optimal path using A* algorithm
        
        Args:
            start: Starting position (row, col)
            goal: Goal position (row, col)
        
        Returns:
            List of positions forming the path, or None if no path exists
        """
        # Priority queue: (f_score, counter, position)
        open_set = [(0, 0, start)]
        counter = 1
        
        # Track visited nodes and their best g_scores
        g_score = {start: 0}
        f_score = {start: self.heuristic(start, goal)}
        
        # Track path reconstruction
        came_from = {}
        
        # Track explored nodes for visualization
        self.explored = set()
        
        while open_set:
            current_f, _, current = heapq.heappop(open_set)
            
            # Skip if we found a better path to this node
            if current_f > f_score.get(current, float('inf')):
                continue
            
            self.explored.add(current)
            
            # Check if we reached the goal
            if current == goal:
                # Reconstruct path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                path.reverse()
                self.path = path
                return path
            
            # Explore neighbors
            for neighbor, move_cost in self.get_neighbors(current):
                tentative_g_score = g_score[current] + move_cost
                
                if tentative_g_score < g_score.get(neighbor, float('inf')):
                    # This path is better
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.heuristic(neighbor, goal)
                    
                    heapq.heappush(open_set, (f_score[neighbor], counter, neighbor))
                    counter += 1
        
        # No path found
        self.path = None
        return None
    
    def get_path_length(self) -> float:
        """
        Calculate the length of the found path
        
        Returns:
            Path length, or -1 if no path exists
        """
        if not hasattr(self, 'path') or self.path is None:
            return -1
        
        length = 0
        for i in range(len(self.path) - 1):
            current = self.path[i]
            next_pos = self.path[i + 1]
            
            dr = abs(next_pos[0] - current[0])
            dc = abs(next_pos[1] - current[1])
            
            if dr + dc == 2:  # Diagonal
                length += self.diagonal_cost
            else:  # Straight
                length += self.straight_cost
        
        return length
    
    def get_explored_count(self) -> int:
        """
        Get number of explored nodes during search
        
        Returns:
            Number of explored nodes
        """
        return len(self.explored) if hasattr(self, 'explored') else 0