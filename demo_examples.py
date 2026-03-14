"""
Demo Examples for AlgoMentor AI
Copy and paste these code examples into the Streamlit app to test the system
"""

# Example 1: Binary Search with Boundary Issue
BINARY_SEARCH_WITH_GAP = """
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low < high:  # ❌ Wrong: should be low <= high
        mid = (low + high) // 2  # ❌ Potential overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1
"""

# Example 2: Binary Search (Correct)
BINARY_SEARCH_CORRECT = """
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:  # ✅ Correct
        mid = low + (high - low) // 2  # ✅ Safe from overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1
"""

# Example 3: Bubble Sort with Issues
BUBBLE_SORT_WITH_GAPS = """
def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        for j in range(n - 1):  # ❌ Inefficient: should be n - i - 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr
"""

# Example 4: Bubble Sort (Correct with Optimization)
BUBBLE_SORT_CORRECT = """
def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        swapped = False  # ✅ Optimization flag
        
        for j in range(n - i - 1):  # ✅ Efficient range
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:  # ✅ Early exit
            break
    
    return arr
"""

# Example 5: BFS with Issues
BFS_WITH_GAPS = """
def bfs(graph, start):
    queue = [start]
    
    while queue:
        node = queue.pop(0)
        
        for neighbor in graph[node]:
            queue.append(neighbor)
    
    return
"""

# Example 6: BFS (Correct)
BFS_CORRECT = """
from collections import deque

def bfs(graph, start):
    visited = set()  # ✅ Visited set
    queue = deque([start])  # ✅ Proper queue
    visited.add(start)
    
    while queue:
        node = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor not in visited:  # ✅ Check visited
                visited.add(neighbor)
                queue.append(neighbor)
    
    return visited
"""

def print_examples():
    """Print all examples with instructions"""
    print("=" * 70)
    print("AlgoMentor AI - Demo Examples")
    print("=" * 70)
    
    examples = [
        ("Binary Search with Gaps", BINARY_SEARCH_WITH_GAP, "1,3,5,7,9,11,13", "7"),
        ("Binary Search (Correct)", BINARY_SEARCH_CORRECT, "1,3,5,7,9,11,13", "7"),
        ("Bubble Sort with Gaps", BUBBLE_SORT_WITH_GAPS, "5,2,8,1,9", ""),
        ("Bubble Sort (Correct)", BUBBLE_SORT_CORRECT, "5,2,8,1,9", ""),
        ("BFS with Gaps", BFS_WITH_GAPS, "", ""),
        ("BFS (Correct)", BFS_CORRECT, "", ""),
    ]
    
    for i, (title, code, array, target) in enumerate(examples, 1):
        print(f"\n{'=' * 70}")
        print(f"Example {i}: {title}")
        print('=' * 70)
        print("\nInstructions:")
        print("1. Copy the code below")
        print("2. Paste it into the AlgoMentor AI code editor")
        if array:
            print(f"3. Set Array: {array}")
        if target:
            print(f"4. Set Target: {target}")
        print("5. Click 'Analyze Code'")
        print("\nCode:")
        print("-" * 70)
        print(code)
        print("-" * 70)
    
    print("\n" + "=" * 70)
    print("Learning Path Test Sequence")
    print("=" * 70)
    print("\nTo see the Learning Path Tracker in action:")
    print("1. Run Example 2 (Binary Search Correct) - Will mark as 'completed'")
    print("2. Run Example 3 (Bubble Sort with Gaps) - Will mark as 'needs_practice'")
    print("3. Run Example 4 (Bubble Sort Correct) - Will update to 'completed'")
    print("4. Run Example 6 (BFS Correct) - Will mark as 'completed'")
    print("\nWatch the sidebar update with your progress!")
    print("=" * 70)

if __name__ == "__main__":
    print_examples()
