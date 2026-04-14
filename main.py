"""
Main entry point for AI-Based Autonomous Navigation System
"""

import os
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent))

from src.data_loader import GridDataLoader
from src.path_planner import PathPlanner
from src.visualizer import GridVisualizer
from src.utils import create_synthetic_grid

def main():
    """Main function to run the autonomous navigation system"""
    
    parser = argparse.ArgumentParser(description='AI-Based Autonomous Navigation System')
    parser.add_argument('--mode', type=str, default='demo', 
                       choices=['demo', 'batch', 'interactive', 'synthetic'],
                       help='Run mode')
    parser.add_argument('--grid-size', type=int, default=10,
                       help='Grid size for synthetic mode')
    parser.add_argument('--obstacle-density', type=float, default=0.15,
                       help='Obstacle density for synthetic mode')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("🤖 AI-Based Autonomous Navigation System")
    print("=" * 60)
    
    if args.mode == 'synthetic':
        run_synthetic_mode(args.grid_size, args.obstacle_density)
    elif args.mode == 'demo':
        run_demo_mode()
    elif args.mode == 'batch':
        run_batch_mode()
    elif args.mode == 'interactive':
        run_interactive_mode()

def run_demo_mode():
    """Run a single demo with visualization"""
    print("\n📊 Running Demo Mode...")
    
    # Load dataset
    loader = GridDataLoader()
    loader.load_dataset()
    
    # Get a random grid
    grid = loader.get_random_grid()
    start, goal, obstacles = loader.extract_positions(grid)
    
    print(f"📐 Grid Size: {len(grid)}x{len(grid[0])}")
    print(f"📍 Start: {start}")
    print(f"🎯 Goal: {goal}")
    print(f"🚧 Obstacles: {len(obstacles)}")
    
    # Find path
    planner = PathPlanner(grid)
    path = planner.find_path(start, goal)
    
    if path:
        print(f"✅ Path found! Length: {len(path)} steps")
        print(f"📏 Optimal path distance: {planner.get_path_length():.2f}")
        print(f"🔍 Nodes explored: {planner.get_explored_count()}")
    else:
        print("❌ No path found!")
        return
    
    # Visualize
    visualizer = GridVisualizer(figsize=(10, 8))
    
    # Create outputs directory
    Path("outputs/images").mkdir(parents=True, exist_ok=True)
    
    # Save visualization
    save_path = "outputs/images/demo_path.png"
    visualizer.visualize_grid(grid, path, planner.explored, 
                            title="AI Autonomous Navigation - Optimal Path",
                            save_path=save_path)
    
    print(f"\n💾 Visualization saved to {save_path}")

def run_synthetic_mode(size: int, obstacle_density: float):
    """Run with synthetic grid"""
    print(f"\n🔧 Running Synthetic Mode...")
    print(f"📐 Grid Size: {size}x{size}")
    print(f"🚧 Obstacle Density: {obstacle_density}")
    
    from src.utils import create_synthetic_grid
    
    grid = create_synthetic_grid(size, obstacle_density)
    
    # Find start and goal
    start = None
    goal = None
    
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 'O':
                start = (i, j)
            elif grid[i][j] == 'G':
                goal = (i, j)
    
    print(f"📍 Start: {start}")
    print(f"🎯 Goal: {goal}")
    
    # Find path
    planner = PathPlanner(grid)
    path = planner.find_path(start, goal)
    
    if path:
        print(f"✅ Path found! Steps: {len(path)}")
        print(f"📏 Path distance: {planner.get_path_length():.2f}")
        print(f"🔍 Explored: {planner.get_explored_count()} nodes")
        
        # Visualize
        visualizer = GridVisualizer()
        Path("outputs/images").mkdir(parents=True, exist_ok=True)
        visualizer.visualize_grid(grid, path, planner.explored,
                                title=f"Autonomous Navigation - {size}x{size} Grid",
                                save_path=f"outputs/images/synthetic_{size}x{size}.png")
    else:
        print("❌ No valid path exists!")
        print("Try reducing obstacle density or increasing grid size")

def run_batch_mode():
    """Run multiple tests and generate statistics"""
    print("\n📊 Running Batch Mode - Testing multiple grid sizes...")
    
    loader = GridDataLoader()
    loader.load_dataset()
    
    grid_sizes = [5, 8, 10, 12, 15]
    results = []
    
    for size in grid_sizes:
        print(f"\n🔄 Testing {size}x{size} grids...")
        grids = loader.get_grids_by_size(size)
        
        if not grids:
            print(f"⚠️ No grids of size {size} found, skipping...")
            continue
        
        success_count = 0
        total_path_length = 0
        total_explored = 0
        
        for grid in grids[:10]:  # Test first 10 grids of each size
            start, goal, _ = loader.extract_positions(grid)
            planner = PathPlanner(grid)
            path = planner.find_path(start, goal)
            
            if path:
                success_count += 1
                total_path_length += planner.get_path_length()
                total_explored += planner.get_explored_count()
        
        if success_count > 0:
            avg_path = total_path_length / success_count
            avg_explored = total_explored / success_count
            results.append({
                'size': size,
                'success_rate': success_count / 10,
                'avg_path_length': avg_path,
                'avg_explored': avg_explored
            })
            
            print(f"  ✅ Success Rate: {success_count/10:.0%}")
            print(f"  📏 Avg Path Length: {avg_path:.2f}")
            print(f"  🔍 Avg Explored: {avg_explored:.0f}")
    
    # Display summary
    print("\n" + "="*50)
    print("📈 SUMMARY STATISTICS")
    print("="*50)
    
    for r in results:
        print(f"Size {r['size']}x{r['size']}: {r['success_rate']:.0%} success, "
              f"Avg path {r['avg_path_length']:.2f}, "
              f"Avg explored {r['avg_explored']:.0f}")
    
    # Plot statistics
    if results:
        visualizer = GridVisualizer()
        path_lengths = [r['avg_path_length'] for r in results]
        explored_counts = [r['avg_explored'] for r in results]
        sizes = [r['size'] for r in results]
        
        visualizer.plot_statistics(path_lengths, explored_counts, sizes)

def run_interactive_mode():
    """Interactive mode for custom grid input"""
    print("\n🎮 Running Interactive Mode...")
    print("Create your own grid!")
    
    size = int(input("Enter grid size (e.g., 5 for 5x5): "))
    
    print(f"\nCreate a {size}x{size} grid:")
    print("  '.' = Empty")
    print("  'X' = Obstacle")
    print("  'O' = Start (only one)")
    print("  'G' = Goal (only one)")
    
    grid = []
    for i in range(size):
        row = input(f"Row {i+1}: ").strip()
        while len(row) != size:
            print(f"Please enter exactly {size} characters!")
            row = input(f"Row {i+1}: ").strip()
        grid.append(list(row))
    
    # Find start and goal
    start = None
    goal = None
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 'O':
                start = (i, j)
            elif grid[i][j] == 'G':
                goal = (i, j)
    
    if not start or not goal:
        print("❌ Missing start (O) or goal (G)!")
        return
    
    print(f"\n📍 Start: {start}")
    print(f"🎯 Goal: {goal}")
    
    # Find path
    planner = PathPlanner(grid)
    path = planner.find_path(start, goal)
    
    if path:
        print(f"✅ Path found! Steps: {len(path)}")
        visualizer = GridVisualizer()
        visualizer.visualize_grid(grid, path, planner.explored,
                                title="Interactive Mode - Found Path")
    else:
        print("❌ No path exists!")

if __name__ == "__main__":
    main()