"""
Data loader for GridPathNet dataset
"""

import pandas as pd
import ast
import numpy as np
from typing import List, Tuple, Dict, Optional
from pathlib import Path
import os

class GridDataLoader:
    """Load and process grid datasets"""
    
    def __init__(self, data_path: str = "data/raw/dataset.csv"):
        """
        Initialize the data loader
        
        Args:
            data_path: Path to the CSV dataset file
        """
        self.data_path = Path(data_path)
        self.df = None
        self.current_index = 0
        
    def load_dataset(self) -> pd.DataFrame:
        """
        Load the GridPathNet dataset from CSV
        
        Returns:
            DataFrame containing all grids
        """
        if not self.data_path.exists():
            print(f"⚠️ Dataset not found at {self.data_path}")
            print("📝 Creating synthetic dataset instead...")
            return self._create_synthetic_dataset()
        
        print(f"📂 Loading dataset from {self.data_path}")
        self.df = pd.read_csv(self.data_path)
        
        # Parse grid matrix from string to list
        if 'grid_matrix' in self.df.columns:
            self.df['grid_matrix'] = self.df['grid_matrix'].apply(
                lambda x: ast.literal_eval(x) if isinstance(x, str) else x
            )
        
        print(f"✅ Loaded {len(self.df)} grid samples")
        return self.df
    
    def _create_synthetic_dataset(self) -> pd.DataFrame:
        """
        Create synthetic dataset if real dataset is not available
        
        Returns:
            DataFrame with synthetic grids
        """
        from .utils import create_synthetic_grid
        
        print("🔄 Generating synthetic grid dataset...")
        
        grids = []
        sizes = [5, 8, 10, 12, 15]
        
        for size in sizes:
            for _ in range(20):  # 20 samples per size
                grid = create_synthetic_grid(size, obstacle_density=0.15)
                grids.append({
                    'filename': f'synthetic_{size}x{size}_{_}',
                    'grid_matrix': grid,
                    'grid_size': size
                })
        
        self.df = pd.DataFrame(grids)
        print(f"✅ Created {len(self.df)} synthetic grid samples")
        return self.df
    
    def get_grid(self, index: int) -> List[List[str]]:
        """
        Get grid at specific index
        
        Args:
            index: Index in dataset
        
        Returns:
            2D grid list
        """
        if self.df is None:
            self.load_dataset()
        
        if 'grid_matrix' in self.df.columns:
            return self.df.iloc[index]['grid_matrix']
        else:
            # Handle other column names
            return self.df.iloc[index].values[0]
    
    def extract_positions(self, grid: List[List[str]]) -> Tuple[Tuple[int, int], Tuple[int, int], List[Tuple[int, int]]]:
        """
        Extract start, goal, and obstacle positions from grid
        
        Args:
            grid: 2D grid list with 'O', 'G', 'X' markers
        
        Returns:
            Tuple of (start_pos, goal_pos, list_of_obstacle_positions)
        """
        start = None
        goal = None
        obstacles = []
        
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                if cell == 'O' or cell == 'S':  # Support both notations
                    start = (i, j)
                elif cell == 'G':
                    goal = (i, j)
                elif cell == 'X' or cell == '#':  # Obstacle
                    obstacles.append((i, j))
        
        if start is None or goal is None:
            raise ValueError(f"Grid missing start (O) or goal (G). Found start={start}, goal={goal}")
        
        return start, goal, obstacles
    
    def get_random_grid(self) -> List[List[str]]:
        """
        Get a random grid from the dataset
        
        Returns:
            Random grid
        """
        if self.df is None:
            self.load_dataset()
        
        random_idx = np.random.randint(0, len(self.df))
        return self.get_grid(random_idx)
    
    def get_grids_by_size(self, size: int) -> List[List[List[str]]]:
        """
        Get all grids of a specific size
        
        Args:
            size: Grid size (e.g., 5 for 5x5)
        
        Returns:
            List of grids of that size
        """
        if self.df is None:
            self.load_dataset()
        
        grids = []
        for idx in range(len(self.df)):
            grid = self.get_grid(idx)
            if len(grid) == size:
                grids.append(grid)
        
        return grids