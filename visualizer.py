import matplotlib.pyplot as plt
import matplotlib.patches as patches
import re

def visualize_algorithm(code, array, target):
    """Create visualizations for different algorithms."""
    
    # Detect algorithm type
    if 'binary' in code.lower() or ('low' in code and 'high' in code and 'mid' in code):
        return visualize_binary_search(array, target)
    elif 'bubble' in code.lower() or ('swap' in code.lower() and 'for' in code):
        return visualize_bubble_sort(array)
    elif 'bfs' in code.lower() or 'breadth' in code.lower():
        return visualize_bfs()
    
    return None

def visualize_binary_search(array, target):
    """Visualize binary search steps."""
    fig, ax = plt.subplots(figsize=(10, 4))
    
    # Simulate binary search
    low, high = 0, len(array) - 1
    steps = []
    
    while low <= high:
        mid = low + (high - low) // 2
        steps.append((low, mid, high))
        
        if array[mid] == target:
            break
        elif array[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    # Draw final step
    if steps:
        low, mid, high = steps[-1]
        
        # Draw array
        for i, val in enumerate(array):
            color = 'lightgreen' if i == mid else 'lightblue' if low <= i <= high else 'lightgray'
            rect = patches.Rectangle((i, 0), 0.8, 1, linewidth=2, edgecolor='black', facecolor=color)
            ax.add_patch(rect)
            ax.text(i + 0.4, 0.5, str(val), ha='center', va='center', fontsize=12, fontweight='bold')
        
        # Add labels
        ax.text(low + 0.4, -0.3, 'LOW', ha='center', fontsize=10, color='blue')
        ax.text(mid + 0.4, -0.3, 'MID', ha='center', fontsize=10, color='green')
        ax.text(high + 0.4, -0.3, 'HIGH', ha='center', fontsize=10, color='blue')
    
    ax.set_xlim(-0.5, len(array))
    ax.set_ylim(-0.5, 1.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Binary Search Visualization (Target: {target})', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def visualize_bubble_sort(array):
    """Visualize bubble sort with bar chart."""
    fig, ax = plt.subplots(figsize=(10, 4))
    
    # Draw bars
    colors = ['skyblue' if i % 2 == 0 else 'lightcoral' for i in range(len(array))]
    bars = ax.bar(range(len(array)), array, color=colors, edgecolor='black', linewidth=1.5)
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, array)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_xlabel('Index', fontsize=12)
    ax.set_ylabel('Value', fontsize=12)
    ax.set_title('Bubble Sort Visualization (Initial State)', fontsize=14, fontweight='bold')
    ax.set_xticks(range(len(array)))
    
    plt.tight_layout()
    return fig

def visualize_bfs():
    """Visualize BFS traversal on a sample graph."""
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Sample graph visualization
    nodes = {
        'A': (2, 3),
        'B': (1, 2),
        'C': (3, 2),
        'D': (0, 1),
        'E': (2, 1),
        'F': (4, 1)
    }
    
    edges = [('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'), ('C', 'E'), ('C', 'F')]
    
    # Draw edges
    for start, end in edges:
        x1, y1 = nodes[start]
        x2, y2 = nodes[end]
        ax.plot([x1, x2], [y1, y2], 'gray', linewidth=2, zorder=1)
    
    # Draw nodes
    for node, (x, y) in nodes.items():
        circle = plt.Circle((x, y), 0.3, color='lightblue', ec='black', linewidth=2, zorder=2)
        ax.add_patch(circle)
        ax.text(x, y, node, ha='center', va='center', fontsize=14, fontweight='bold', zorder=3)
    
    ax.set_xlim(-0.5, 4.5)
    ax.set_ylim(0.5, 3.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('BFS Traversal Visualization (Sample Graph)', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig
