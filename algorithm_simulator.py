"""
Algorithm Simulator Module
Simulates algorithm execution and records internal states step-by-step.
"""

def simulate_binary_search(arr, target):
    """
    Simulate binary search execution and return step-by-step states.
    
    Args:
        arr: Sorted array to search in
        target: Value to search for
    
    Returns:
        List of state dictionaries containing step information
    """
    steps = []
    low = 0
    high = len(arr) - 1
    step_num = 1
    
    while low <= high:
        mid = low + (high - low) // 2
        value = arr[mid]
        
        # Record current state
        steps.append({
            'step': step_num,
            'low': low,
            'high': high,
            'mid': mid,
            'value': value,
            'array': arr.copy(),
            'comparison': f"arr[{mid}] = {value} vs target = {target}"
        })
        step_num += 1
        
        # Check if found
        if value == target:
            steps.append({
                'step': step_num,
                'action': 'FOUND',
                'result': f"Target {target} found at index {mid}",
                'array': arr.copy(),
                'found_index': mid
            })
            return steps
        
        # Move search space
        elif value < target:
            steps.append({
                'step': step_num,
                'action': 'move right',
                'reason': f"{value} < {target}, search right half",
                'array': arr.copy(),
                'old_low': low,
                'new_low': mid + 1
            })
            low = mid + 1
        else:
            steps.append({
                'step': step_num,
                'action': 'move left',
                'reason': f"{value} > {target}, search left half",
                'array': arr.copy(),
                'old_high': high,
                'new_high': mid - 1
            })
            high = mid - 1
        
        step_num += 1
    
    # Not found
    steps.append({
        'step': step_num,
        'action': 'NOT FOUND',
        'result': f"Target {target} not found in array",
        'array': arr.copy()
    })
    
    return steps


def simulate_bubble_sort(arr):
    """
    Simulate bubble sort execution and return step-by-step states.
    
    Args:
        arr: Array to sort
    
    Returns:
        List of state dictionaries containing step information
    """
    steps = []
    arr_copy = arr.copy()
    n = len(arr_copy)
    step_num = 1
    
    steps.append({
        'step': step_num,
        'action': 'START',
        'array': arr_copy.copy(),
        'message': f"Initial array: {arr_copy}"
    })
    step_num += 1
    
    for i in range(n):
        swapped = False
        
        steps.append({
            'step': step_num,
            'action': 'PASS START',
            'pass_num': i + 1,
            'array': arr_copy.copy(),
            'message': f"Pass {i + 1}: Comparing adjacent elements"
        })
        step_num += 1
        
        for j in range(n - i - 1):
            # Record comparison
            steps.append({
                'step': step_num,
                'action': 'COMPARE',
                'index1': j,
                'index2': j + 1,
                'value1': arr_copy[j],
                'value2': arr_copy[j + 1],
                'array': arr_copy.copy(),
                'comparison': f"arr[{j}] = {arr_copy[j]} vs arr[{j+1}] = {arr_copy[j+1]}"
            })
            step_num += 1
            
            # Swap if needed
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True
                
                steps.append({
                    'step': step_num,
                    'action': 'SWAP',
                    'index1': j,
                    'index2': j + 1,
                    'array': arr_copy.copy(),
                    'message': f"Swapped: {arr_copy[j+1]} ↔ {arr_copy[j]}"
                })
                step_num += 1
        
        steps.append({
            'step': step_num,
            'action': 'PASS END',
            'pass_num': i + 1,
            'array': arr_copy.copy(),
            'swapped': swapped,
            'message': f"Pass {i + 1} complete. Swapped: {swapped}"
        })
        step_num += 1
        
        # Early exit optimization
        if not swapped:
            steps.append({
                'step': step_num,
                'action': 'EARLY EXIT',
                'array': arr_copy.copy(),
                'message': "No swaps in this pass - array is sorted!"
            })
            break
    
    steps.append({
        'step': step_num,
        'action': 'COMPLETE',
        'array': arr_copy.copy(),
        'message': f"Sorting complete: {arr_copy}"
    })
    
    return steps


def simulate_bfs(graph, start):
    """
    Simulate BFS traversal and return step-by-step states.
    
    Args:
        graph: Dictionary representing adjacency list
        start: Starting node
    
    Returns:
        List of state dictionaries containing step information
    """
    from collections import deque
    
    steps = []
    visited = set()
    queue = deque([start])
    visited.add(start)
    step_num = 1
    
    steps.append({
        'step': step_num,
        'action': 'START',
        'start_node': start,
        'queue': list(queue),
        'visited': list(visited),
        'message': f"Starting BFS from node {start}"
    })
    step_num += 1
    
    while queue:
        node = queue.popleft()
        
        steps.append({
            'step': step_num,
            'action': 'DEQUEUE',
            'node': node,
            'queue': list(queue),
            'visited': list(visited),
            'message': f"Processing node: {node}"
        })
        step_num += 1
        
        # Explore neighbors
        if node in graph:
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    
                    steps.append({
                        'step': step_num,
                        'action': 'ENQUEUE',
                        'node': neighbor,
                        'parent': node,
                        'queue': list(queue),
                        'visited': list(visited),
                        'message': f"Discovered {neighbor} from {node}"
                    })
                    step_num += 1
                else:
                    steps.append({
                        'step': step_num,
                        'action': 'SKIP',
                        'node': neighbor,
                        'reason': 'already visited',
                        'queue': list(queue),
                        'visited': list(visited),
                        'message': f"Skipping {neighbor} (already visited)"
                    })
                    step_num += 1
    
    steps.append({
        'step': step_num,
        'action': 'COMPLETE',
        'visited': list(visited),
        'message': f"BFS complete. Visited nodes: {list(visited)}"
    })
    
    return steps


def detect_algorithm_type(code):
    """
    Detect which algorithm is being implemented in the code.
    
    Args:
        code: Source code string
    
    Returns:
        Algorithm type string or None
    """
    code_lower = code.lower()
    
    if 'binary' in code_lower or ('low' in code_lower and 'high' in code_lower and 'mid' in code_lower):
        return 'binary_search'
    elif 'bubble' in code_lower or ('swap' in code_lower and 'for' in code_lower):
        return 'bubble_sort'
    elif 'bfs' in code_lower or 'breadth' in code_lower or ('queue' in code_lower and 'graph' in code_lower):
        return 'bfs'
    
    return None


def simulate_algorithm(code, array=None, target=None, graph=None, start_node=None):
    """
    Main simulation dispatcher that detects algorithm type and runs appropriate simulation.
    
    Args:
        code: Source code to analyze
        array: Input array for search/sort algorithms
        target: Target value for search algorithms
        graph: Graph structure for graph algorithms
        start_node: Starting node for graph algorithms
    
    Returns:
        List of simulation steps
    """
    algo_type = detect_algorithm_type(code)
    
    if algo_type == 'binary_search' and array is not None and target is not None:
        return simulate_binary_search(sorted(array), target)
    elif algo_type == 'bubble_sort' and array is not None:
        return simulate_bubble_sort(array)
    elif algo_type == 'bfs' and graph is not None and start_node is not None:
        return simulate_bfs(graph, start_node)
    
    return []
