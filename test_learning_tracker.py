"""
Test script for Learning Path Tracker
Run this to see how the learning tracker works
"""

from learning_tracker import (
    update_progress,
    generate_learning_path,
    get_learning_statistics,
    get_recent_activity,
    get_next_recommendation,
    reset_progress
)

def test_learning_tracker():
    print("=" * 60)
    print("Testing Learning Path Tracker")
    print("=" * 60)
    
    # Reset progress for clean test
    print("\n1. Resetting progress...")
    reset_progress()
    print("✓ Progress reset")
    
    # Simulate student attempting Binary Search with no gaps
    print("\n2. Student attempts Binary Search (no gaps)...")
    update_progress("Binary Search", has_gaps=False)
    print("✓ Binary Search marked as completed")
    
    # Simulate student attempting Bubble Sort with gaps
    print("\n3. Student attempts Bubble Sort (with gaps)...")
    gaps = [{"concept": "Bubble Sort", "issue": "Missing optimization"}]
    update_progress("Bubble Sort", has_gaps=True, gap_details=gaps)
    print("✓ Bubble Sort marked as needs practice")
    
    # Simulate student attempting BFS with gaps
    print("\n4. Student attempts BFS (with gaps)...")
    gaps = [{"concept": "BFS", "issue": "Missing visited set"}]
    update_progress("Breadth First Search", has_gaps=True, gap_details=gaps)
    print("✓ BFS marked as needs practice")
    
    # Get statistics
    print("\n5. Learning Statistics:")
    print("-" * 60)
    stats = get_learning_statistics()
    print(f"   Total Algorithms Attempted: {stats['total_algorithms_attempted']}")
    print(f"   Algorithms Completed: {stats['algorithms_completed']}")
    print(f"   Algorithms Need Practice: {stats['algorithms_need_practice']}")
    print(f"   Completion Rate: {stats['completion_rate']}%")
    print(f"   Total Sessions: {stats['total_sessions']}")
    
    # Generate learning path
    print("\n6. Learning Path:")
    print("-" * 60)
    path = generate_learning_path()
    
    if path['completed']:
        print("   Completed ✓")
        for algo in path['completed']:
            print(f"      ✅ {algo}")
    
    if path['needs_practice']:
        print("\n   Needs Practice")
        for algo in path['needs_practice']:
            print(f"      🔄 {algo}")
    
    if path['recommended']:
        print("\n   Recommended Next")
        for algo in path['recommended']:
            print(f"      📌 {algo}")
    
    # Get next recommendation
    print("\n7. Next Recommendation:")
    print("-" * 60)
    next_rec = get_next_recommendation()
    print(f"   Algorithm: {next_rec['algorithm']}")
    print(f"   Reason: {next_rec['reason']}")
    print(f"   Priority: {next_rec['priority']}")
    
    # Show recent activity
    print("\n8. Recent Activity:")
    print("-" * 60)
    recent = get_recent_activity(limit=5)
    for activity in recent:
        algo = activity['algorithm']
        status = activity['status']
        gaps = activity.get('gaps_detected', 0)
        print(f"   • {algo}: {status} ({gaps} gaps detected)")
    
    print("\n" + "=" * 60)
    print("Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_learning_tracker()
