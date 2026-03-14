"""
Activity Tracker Module
Tracks and displays learning session events
"""

from datetime import datetime
from collections import deque

# In-memory activity log (session-based)
activity_log = deque(maxlen=50)  # Keep last 50 activities

def log_activity(activity_type, details=""):
    """
    Log a learning activity.
    
    Args:
        activity_type: Type of activity (e.g., 'algorithm_detected', 'gap_found')
        details: Additional details about the activity
    """
    activity = {
        "type": activity_type,
        "details": details,
        "timestamp": datetime.now(),
        "icon": get_activity_icon(activity_type)
    }
    activity_log.append(activity)

def get_activity_icon(activity_type):
    """Get icon for activity type."""
    icons = {
        "algorithm_detected": "🔍",
        "gap_found": "⚠️",
        "gap_fixed": "✅",
        "simulation_started": "▶️",
        "simulation_completed": "✓",
        "prediction_correct": "🎯",
        "prediction_incorrect": "❌",
        "progress_saved": "💾",
        "code_typed": "⌨️",
        "visualization_shown": "📊"
    }
    return icons.get(activity_type, "•")

def get_recent_activities(limit=10):
    """
    Get recent activities.
    
    Args:
        limit: Maximum number of activities to return
    
    Returns:
        List of recent activities
    """
    activities = list(activity_log)
    return activities[-limit:] if len(activities) > limit else activities

def format_activity_for_display(activity):
    """
    Format activity for UI display.
    
    Args:
        activity: Activity dictionary
    
    Returns:
        Formatted string for display
    """
    timestamp = activity["timestamp"].strftime("%H:%M:%S")
    icon = activity["icon"]
    details = activity["details"]
    
    return f"{icon} {details} • {timestamp}"

def get_session_summary():
    """
    Get summary of current session activities.
    
    Returns:
        Dictionary with session statistics
    """
    if not activity_log:
        return {
            "total_activities": 0,
            "algorithms_detected": 0,
            "gaps_found": 0,
            "predictions_made": 0,
            "predictions_correct": 0
        }
    
    activities = list(activity_log)
    
    return {
        "total_activities": len(activities),
        "algorithms_detected": sum(1 for a in activities if a["type"] == "algorithm_detected"),
        "gaps_found": sum(1 for a in activities if a["type"] == "gap_found"),
        "predictions_made": sum(1 for a in activities if a["type"] in ["prediction_correct", "prediction_incorrect"]),
        "predictions_correct": sum(1 for a in activities if a["type"] == "prediction_correct")
    }

def clear_activity_log():
    """Clear all activities from the log."""
    activity_log.clear()
