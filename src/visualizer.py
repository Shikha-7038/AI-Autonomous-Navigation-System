"""
Visualization module for grid, path, and simulation
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from typing import List, Tuple, Optional
from matplotlib.animation import FuncAnimation

class GridVisualizer:
    """Visualize grids, paths, and navigation simulation"""
    
    def __init__(self, figsize=(10, 10)):
        """
        Initialize visualizer
        
        Args:
            figsize: Figure size for plots
        """
        self.figsize = figsize
        self.colors = {
            'empty': 'white',
            'obstacle': 'black',
            'start': 'green',
            'goal': 'red',
            'path': 'blue',
            'explored': 'lightgray',
            'current': 'orange'
        }
    
    def visualize_grid(self, grid: List[List[str]], 
                       path: Optional[List[Tuple[int, int]]] = None,
                       explored: Optional[set] = None,
                       title: str = "Grid Layout",
                       save_path: Optional[str] = None):
        """
        Visualize grid with optional path and explored nodes
        
        Args:
            grid: 2D grid
            path: Optional path to highlight
            explored: Optional set of explored nodes
            title: Plot title
            save_path: Path to save image (optional)
        """
        height, width = len(grid), len(grid[0])
        
        fig, ax = plt.subplots(figsize=self.figsize)
        
        # Create colormap
        color_matrix = np.zeros((height, width, 4))  # RGBA
        
        for i in range(height):
            for j in range(width):
                cell = grid[i][j]
                
                if cell == 'X':
                    color = self.colors['obstacle']
                    alpha = 1.0
                elif cell == 'O':
                    color = self.colors['start']
                    alpha = 1.0
                elif cell == 'G':
                    color = self.colors['goal']
                    alpha = 1.0
                else:
                    if explored and (i, j) in explored:
                        color = self.colors['explored']
                        alpha = 0.5
                    else:
                        color = self.colors['empty']
                        alpha = 1.0
                
                # Convert color name to RGB
                rgb = self._color_to_rgb(color)
                color_matrix[i, j] = [rgb[0], rgb[1], rgb[2], alpha]
        
        ax.imshow(color_matrix)
        
        # Draw path if provided
        if path:
            path_y, path_x = zip(*path)
            ax.plot(path_x, path_y, color=self.colors['path'], 
                   linewidth=3, marker='o', markersize=8, label='Path')
        
        # Add grid lines
        ax.set_xticks(np.arange(-0.5, width, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, height, 1), minor=True)
        ax.grid(which='minor', color='gray', linestyle='-', linewidth=0.5)
        
        # Add labels
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Column', fontsize=12)
        ax.set_ylabel('Row', fontsize=12)
        
        # Add legend
        legend_elements = [
            patches.Patch(color=self.colors['start'], label='Start'),
            patches.Patch(color=self.colors['goal'], label='Goal'),
            patches.Patch(color=self.colors['obstacle'], label='Obstacle'),
            patches.Patch(color=self.colors['path'], label='Optimal Path'),
            patches.Patch(color=self.colors['explored'], label='Explored Nodes')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            print(f"💾 Saved visualization to {save_path}")
        
        plt.show()
    
    def animate_path(self, grid: List[List[str]], 
                    path: List[Tuple[int, int]],
                    explored: set,
                    interval: int = 200,
                    save_path: Optional[str] = None):
        """
        Create animation of agent moving along path
        
        Args:
            grid: 2D grid
            path: Path to follow
            explored: Set of explored nodes
            interval: Frame interval in milliseconds
            save_path: Path to save animation (optional)
        """
        height, width = len(grid), len(grid[0])
        
        fig, ax = plt.subplots(figsize=self.figsize)
        
        def update(frame):
            ax.clear()
            
            # Draw base grid
            color_matrix = np.zeros((height, width, 4))
            for i in range(height):
                for j in range(width):
                    cell = grid[i][j]
                    
                    if cell == 'X':
                        color = self.colors['obstacle']
                    elif cell == 'O':
                        color = self.colors['start']
                    elif cell == 'G':
                        color = self.colors['goal']
                    else:
                        if (i, j) in explored:
                            color = self.colors['explored']
                        else:
                            color = self.colors['empty']
                    
                    rgb = self._color_to_rgb(color)
                    alpha = 0.3 if (i, j) in explored and (i, j) not in path[:frame] else 1.0
                    color_matrix[i, j] = [rgb[0], rgb[1], rgb[2], alpha]
            
            ax.imshow(color_matrix)
            
            # Draw path up to current frame
            if frame < len(path):
                current_path = path[:frame+1]
                path_y, path_x = zip(*current_path)
                ax.plot(path_x, path_y, color=self.colors['path'], 
                       linewidth=3, marker='o', markersize=8)
                
                # Highlight current position
                current = path[frame]
                ax.plot(current[1], current[0], 'o', 
                       color=self.colors['current'], markersize=12, zorder=10)
            
            # Add grid lines
            ax.set_xticks(np.arange(-0.5, width, 1), minor=True)
            ax.set_yticks(np.arange(-0.5, height, 1), minor=True)
            ax.grid(which='minor', color='gray', linestyle='-', linewidth=0.5)
            
            ax.set_title(f"Agent Navigation - Step {frame+1}/{len(path)}", 
                        fontsize=14, fontweight='bold')
            
            return []
        
        anim = FuncAnimation(fig, update, frames=len(path), 
                           interval=interval, repeat=False, blit=True)
        
        if save_path:
            anim.save(save_path, writer='pillow', fps=5)
            print(f"💾 Saved animation to {save_path}")
        
        plt.show()
        return anim
    
    def _color_to_rgb(self, color_name: str) -> Tuple[float, float, float]:
        """Convert color name to RGB tuple"""
        color_map = {
            'white': (1.0, 1.0, 1.0),
            'black': (0.0, 0.0, 0.0),
            'green': (0.0, 1.0, 0.0),
            'red': (1.0, 0.0, 0.0),
            'blue': (0.0, 0.0, 1.0),
            'lightgray': (0.8, 0.8, 0.8),
            'orange': (1.0, 0.65, 0.0)
        }
        return color_map.get(color_name, (1.0, 1.0, 1.0))
    
    def plot_statistics(self, path_lengths: List[float], 
                       explored_counts: List[int],
                       grid_sizes: List[int]):
        """
        Plot statistics across different grid sizes
        
        Args:
            path_lengths: List of path lengths
            explored_counts: List of explored node counts
            grid_sizes: List of grid sizes
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Path length vs grid size
        ax1.plot(grid_sizes, path_lengths, 'bo-', linewidth=2, markersize=8)
        ax1.set_xlabel('Grid Size (N x N)', fontsize=12)
        ax1.set_ylabel('Optimal Path Length', fontsize=12)
        ax1.set_title('Path Length vs Grid Size', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        # Explored nodes vs grid size
        ax2.plot(grid_sizes, explored_counts, 'ro-', linewidth=2, markersize=8)
        ax2.set_xlabel('Grid Size (N x N)', fontsize=12)
        ax2.set_ylabel('Number of Explored Nodes', fontsize=12)
        ax2.set_title('Exploration vs Grid Size', fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()