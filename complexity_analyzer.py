"""
Complexity Analyzer Module
Analyzes time and space complexity of detected algorithms
"""

# Algorithm complexity database
ALGORITHM_COMPLEXITY = {
    "binary_search": {
        "time": "O(log n)",
        "space": "O(1)",
        "rating": "Excellent",
        "description": "Logarithmic time makes this very efficient for large datasets",
        "best_case": "O(1)",
        "worst_case": "O(log n)",
        "average_case": "O(log n)"
    },
    "bubble_sort": {
        "time": "O(n²)",
        "space": "O(1)",
        "rating": "Poor",
        "description": "Quadratic time complexity makes this inefficient for large arrays",
        "best_case": "O(n)",
        "worst_case": "O(n²)",
        "average_case": "O(n²)"
    },
    "bfs": {
        "time": "O(V + E)",
        "space": "O(V)",
        "rating": "Good",
        "description": "Linear time relative to vertices and edges, efficient for graph traversal",
        "best_case": "O(V + E)",
        "worst_case": "O(V + E)",
        "average_case": "O(V + E)"
    }
}

def get_complexity_analysis(algorithm_type):
    """
    Get complexity analysis for a detected algorithm.
    
    Args:
        algorithm_type: Algorithm identifier (e.g., 'binary_search')
    
    Returns:
        Dictionary with complexity information or None
    """
    return ALGORITHM_COMPLEXITY.get(algorithm_type)

def get_rating_color(rating):
    """
    Get color code for complexity rating.
    
    Args:
        rating: Rating string (Excellent, Good, Poor)
    
    Returns:
        Color name for Streamlit styling
    """
    rating_colors = {
        "Excellent": "green",
        "Good": "blue",
        "Poor": "red",
        "Fair": "orange"
    }
    return rating_colors.get(rating, "gray")

def get_rating_emoji(rating):
    """
    Get emoji for complexity rating.
    
    Args:
        rating: Rating string
    
    Returns:
        Emoji string
    """
    rating_emojis = {
        "Excellent": "🌟",
        "Good": "✅",
        "Poor": "⚠️",
        "Fair": "🔶"
    }
    return rating_emojis.get(rating, "ℹ️")

def format_complexity_display(complexity_info):
    """
    Format complexity information for display.
    
    Args:
        complexity_info: Dictionary with complexity data
    
    Returns:
        Formatted dictionary for UI display
    """
    if not complexity_info:
        return None
    
    return {
        "time_complexity": complexity_info["time"],
        "space_complexity": complexity_info["space"],
        "rating": complexity_info["rating"],
        "emoji": get_rating_emoji(complexity_info["rating"]),
        "color": get_rating_color(complexity_info["rating"]),
        "description": complexity_info["description"],
        "cases": {
            "best": complexity_info["best_case"],
            "average": complexity_info["average_case"],
            "worst": complexity_info["worst_case"]
        }
    }
