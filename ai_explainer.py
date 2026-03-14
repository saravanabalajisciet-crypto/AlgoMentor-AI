def generate_explanation(gap):
    """Generate beginner-friendly AI explanations for detected gaps."""
    
    explanations = {
        'Binary Search': {
            'Incorrect boundary condition': (
                "🎯 Your binary search loop condition may skip the final element.\n\n"
                "**Why this matters:** When you use `while low < high`, the loop stops when "
                "`low` equals `high`, meaning you never check the last remaining element.\n\n"
                "**The fix:** Use `while low <= high` to ensure you check all elements, "
                "including when the search space narrows down to a single element.\n\n"
                "**Example:**\n"
                "```python\n"
                "# ❌ Wrong\n"
                "while low < high:\n"
                "    # May miss the element at index 'low'\n\n"
                "# ✅ Correct\n"
                "while low <= high:\n"
                "    # Checks all elements including the last one\n"
                "```"
            ),
            'Potential integer overflow': (
                "⚠️ Your mid calculation could cause issues with very large arrays.\n\n"
                "**Why this matters:** Using `(low + high) // 2` can overflow if `low + high` "
                "exceeds the maximum integer value in some languages.\n\n"
                "**The fix:** Use `low + (high - low) // 2` which is mathematically equivalent "
                "but avoids overflow.\n\n"
                "**Example:**\n"
                "```python\n"
                "# ❌ Can overflow\n"
                "mid = (low + high) // 2\n\n"
                "# ✅ Safe from overflow\n"
                "mid = low + (high - low) // 2\n"
                "```"
            )
        },
        'Bubble Sort': {
            'Missing optimization': (
                "🚀 Your bubble sort can be optimized with an early exit strategy.\n\n"
                "**Why this matters:** If the array becomes sorted before all passes complete, "
                "you're doing unnecessary work.\n\n"
                "**The fix:** Use a `swapped` flag to track if any swaps occurred in a pass. "
                "If no swaps happen, the array is sorted and you can exit early.\n\n"
                "**Example:**\n"
                "```python\n"
                "for i in range(len(arr)):\n"
                "    swapped = False\n"
                "    for j in range(len(arr) - i - 1):\n"
                "        if arr[j] > arr[j + 1]:\n"
                "            arr[j], arr[j + 1] = arr[j + 1], arr[j]\n"
                "            swapped = True\n"
                "    if not swapped:\n"
                "        break  # Array is sorted!\n"
                "```"
            ),
            'Inefficient iteration': (
                "⏱️ Your inner loop is doing redundant comparisons.\n\n"
                "**Why this matters:** After each pass, the largest unsorted element bubbles "
                "to its final position. You don't need to check it again.\n\n"
                "**The fix:** Reduce the inner loop range by the pass number to skip already "
                "sorted elements at the end.\n\n"
                "**Example:**\n"
                "```python\n"
                "# ❌ Checks already sorted elements\n"
                "for i in range(len(arr)):\n"
                "    for j in range(len(arr) - 1):\n\n"
                "# ✅ Skips sorted elements\n"
                "for i in range(len(arr)):\n"
                "    for j in range(len(arr) - i - 1):\n"
                "```"
            )
        },
        'Breadth First Search': {
            'Missing visited set': (
                "🔄 Your BFS is missing a visited set, which can cause infinite loops!\n\n"
                "**Why this matters:** In graphs with cycles, you might visit the same node "
                "multiple times, leading to infinite loops and incorrect results.\n\n"
                "**The fix:** Use a `visited` set to track which nodes you've already processed.\n\n"
                "**Example:**\n"
                "```python\n"
                "from collections import deque\n\n"
                "def bfs(graph, start):\n"
                "    visited = set()  # Track visited nodes\n"
                "    queue = deque([start])\n"
                "    visited.add(start)\n"
                "    \n"
                "    while queue:\n"
                "        node = queue.popleft()\n"
                "        for neighbor in graph[node]:\n"
                "            if neighbor not in visited:\n"
                "                visited.add(neighbor)\n"
                "                queue.append(neighbor)\n"
                "```"
            ),
            'Missing queue data structure': (
                "📦 BFS requires a queue (FIFO) data structure to work correctly.\n\n"
                "**Why this matters:** BFS explores nodes level by level. A queue ensures you "
                "process nodes in the order they were discovered.\n\n"
                "**The fix:** Use Python's `collections.deque` for efficient queue operations.\n\n"
                "**Example:**\n"
                "```python\n"
                "from collections import deque\n\n"
                "queue = deque([start_node])\n"
                "while queue:\n"
                "    node = queue.popleft()  # Remove from front\n"
                "    # Process node...\n"
                "    queue.append(neighbor)  # Add to back\n"
                "```"
            )
        }
    }
    
    concept = gap['concept']
    issue = gap['issue']
    
    if concept in explanations and issue in explanations[concept]:
        return explanations[concept][issue]
    
    return f"**Issue detected:** {gap['explanation']}"
