"""
Utility functions for the Autonomous Navigation System
"""

import numpy as np
import random
from typing import List, Tuple, Optional

def create_synthetic_grid(size: int = 10, obstacle_density: float = 0.2) -> List[List[str]]:
    """
    Create a synthetic grid if dataset is not available
    
    Args:
        size: Grid size (size x size)
        obstacle_density: Percentage of obstacles (0.0 to 1.0)
    
    Returns:
        2D grid with 'O' (start), 'G' (goal), 'X' (obstacle), '.' (empty)
    """
    grid = [['.' for _ in range(size)] for _ in range(size)]
    
    # Set start at top-left
    grid[0][0] = 'O'
    
    # Set goal at bottom-right
    grid[size-1][size-1] = 'G'
    
    # Add random obstacles
    num_obstacles = int(size * size * obstacle_density)
    obstacles_added = 0
    
    while obstacles_added < num_obstacles:
        row = random.randint(0, size-1)
        col = random.randint(0, size-1)
        
        # Don't place obstacles on start or goal
        if (row, col) != (0, 0) and (row, col) != (size-1, size-1) and grid[row][col] == '.':
            grid[row][col] = 'X'
            obstacles_added += 1
    
    return grid

def grid_to_numpy(grid: List[List[str]]) -> np.ndarray:
    """
    Convert grid to numpy array for visualization
    
    Args:
        grid: 2D list grid
    
    Returns:
        Numpy array with numeric values (0=empty, 1=obstacle, 2=start, 3=goal)
    """
    mapping = {
        '.': 0,   # Empty
        'X': 1,   # Obstacle
        'O': 2,   # Start
        'G': 3    # Goal
    }
    
    height, width = len(grid), len(grid[0])
    arr = np.zeros((height, width), dtype=np.int32)
    
    for i in range(height):
        for j in range(width):
            arr[i, j] = mapping.get(grid[i][j], 0)
    
    return arr

def is_valid_position(pos: Tuple[int, int], grid: List[List[str]]) -> bool:
    """
    Check if a position is valid (within bounds and not an obstacle)
    
    Args:
        pos: (row, col) position
        grid: Grid layout
    
    Returns:
        True if position is valid
    """
    row, col = pos
    height, width = len(grid), len(grid[0])
    
    if row < 0 or row >= height or col < 0 or col >= width:
        return False
    
    return grid[row][col] != 'X'

def manhattan_distance(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> int:
    """
    Calculate Manhattan distance between two points
    
    Args:
        pos1: First position (row, col)
        pos2: Second position (row, col)
    
    Returns:
        Manhattan distance
    """
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def euclidean_distance(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
    """
    Calculate Euclidean distance between two points
    
    Args:
        pos1: First position (row, col)
        pos2: Second position (row, col)
    
    Returns:
        Euclidean distance
    """
    return np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)