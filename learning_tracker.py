"""
Learning Path Tracker Module
Tracks student progress and generates personalized learning paths.
"""

import json
import os
from datetime import datetime

PROGRESS_FILE = "student_progress.json"

# Define algorithm learning sequence
ALGORITHM_SEQUENCE = [
    "Binary Search",
    "Bubble Sort",
    "Breadth First Search",
    "Depth First Search",
    "Quick Sort",
    "Merge Sort",
    "Dijkstra's Algorithm",
    "Dynamic Programming"
]


def load_progress():
    """Load student progress from JSON file."""
    if os.path.exists(PROGRESS_FILE):
        try:
            with open(PROGRESS_FILE, 'r') as f:
                return json.load(f)
        except:
            return initialize_progress()
    return initialize_progress()


def initialize_progress():
    """Initialize empty progress structure."""
    return {
        "student_progress": {},
        "history": [],
        "last_updated": None
    }


def save_progress(progress_data):
    """Save student progress to JSON file."""
    progress_data["last_updated"] = datetime.now().isoformat()
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(progress_data, f, indent=2)


def update_progress(algorithm_name, has_gaps, gap_details=None):
    """
    Update student progress for a specific algorithm.
    
    Args:
        algorithm_name: Name of the algorithm attempted
        has_gaps: Boolean indicating if concept gaps were detected
        gap_details: List of gap dictionaries (optional)
    
    Returns:
        Updated progress data
    """
    progress_data = load_progress()
    
    # Determine status
    if has_gaps:
        status = "needs_practice"
    else:
        status = "completed"
    
    # Update progress
    progress_data["student_progress"][algorithm_name] = status
    
    # Add to history
    history_entry = {
        "algorithm": algorithm_name,
        "status": status,
        "timestamp": datetime.now().isoformat(),
        "gaps_detected": len(gap_details) if gap_details else 0
    }
    
    if gap_details:
        history_entry["gap_concepts"] = [gap.get('concept', '') for gap in gap_details]
    
    progress_data["history"].append(history_entry)
    
    # Save to file
    save_progress(progress_data)
    
    return progress_data


def get_completed_algorithms():
    """Get list of completed algorithms."""
    progress_data = load_progress()
    completed = []
    
    for algo, status in progress_data["student_progress"].items():
        if status == "completed":
            completed.append(algo)
    
    return completed


def get_needs_practice_algorithms():
    """Get list of algorithms that need more practice."""
    progress_data = load_progress()
    needs_practice = []
    
    for algo, status in progress_data["student_progress"].items():
        if status == "needs_practice":
            needs_practice.append(algo)
    
    return needs_practice


def generate_learning_path():
    """
    Generate personalized learning path based on current progress.
    
    Returns:
        Dictionary with completed, needs_practice, and recommended algorithms
    """
    progress_data = load_progress()
    student_progress = progress_data["student_progress"]
    
    completed = []
    needs_practice = []
    recommended = []
    
    # Categorize algorithms
    for algo in ALGORITHM_SEQUENCE:
        status = student_progress.get(algo, "not_started")
        
        if status == "completed":
            completed.append(algo)
        elif status == "needs_practice":
            needs_practice.append(algo)
        elif status == "not_started":
            # Recommend next algorithms in sequence
            if len(recommended) < 3:  # Recommend up to 3 new algorithms
                recommended.append(algo)
    
    # If student has completed basics, recommend advanced topics
    if "Binary Search" in completed and "Bubble Sort" in completed:
        if "Quick Sort" not in student_progress and "Quick Sort" not in recommended:
            if len(recommended) < 3:
                recommended.append("Quick Sort")
    
    return {
        "completed": completed,
        "needs_practice": needs_practice,
        "recommended": recommended,
        "total_attempted": len(student_progress),
        "completion_rate": calculate_completion_rate(student_progress)
    }


def calculate_completion_rate(student_progress):
    """Calculate percentage of algorithms completed successfully."""
    if not student_progress:
        return 0.0
    
    completed_count = sum(1 for status in student_progress.values() if status == "completed")
    total_attempted = len(student_progress)
    
    return round((completed_count / total_attempted) * 100, 1) if total_attempted > 0 else 0.0


def get_learning_statistics():
    """Get overall learning statistics."""
    progress_data = load_progress()
    student_progress = progress_data["student_progress"]
    history = progress_data["history"]
    
    stats = {
        "total_algorithms_attempted": len(student_progress),
        "algorithms_completed": sum(1 for s in student_progress.values() if s == "completed"),
        "algorithms_need_practice": sum(1 for s in student_progress.values() if s == "needs_practice"),
        "total_sessions": len(history),
        "completion_rate": calculate_completion_rate(student_progress),
        "last_updated": progress_data.get("last_updated", "Never")
    }
    
    return stats


def get_recent_activity(limit=5):
    """Get recent learning activity."""
    progress_data = load_progress()
    history = progress_data["history"]
    
    # Return most recent activities
    return history[-limit:] if len(history) > limit else history


def reset_progress():
    """Reset all learning progress (for testing purposes)."""
    progress_data = initialize_progress()
    save_progress(progress_data)
    return progress_data


def get_next_recommendation():
    """Get the next recommended algorithm to practice."""
    learning_path = generate_learning_path()
    
    # Prioritize algorithms that need practice
    if learning_path["needs_practice"]:
        return {
            "algorithm": learning_path["needs_practice"][0],
            "reason": "You have concept gaps in this algorithm. Practice it again to master it.",
            "priority": "high"
        }
    
    # Otherwise recommend next in sequence
    if learning_path["recommended"]:
        return {
            "algorithm": learning_path["recommended"][0],
            "reason": "This is the next algorithm in your learning path.",
            "priority": "medium"
        }
    
    # All done!
    return {
        "algorithm": "Advanced Topics",
        "reason": "Great job! You've completed the core algorithms. Explore advanced topics.",
        "priority": "low"
    }
