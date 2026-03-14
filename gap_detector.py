import re

def detect_gaps(code):
    """Detect conceptual gaps in algorithm code using pattern recognition."""
    gaps = []
    
    # Binary Search detection
    if 'binary' in code.lower() or ('low' in code and 'high' in code and 'mid' in code):
        # Check for incorrect loop condition
        if re.search(r'while\s+\w+\s*<\s*\w+', code) and 'while' in code:
            if not re.search(r'while\s+\w+\s*<=\s*\w+', code):
                gaps.append({
                    'concept': 'Binary Search',
                    'issue': 'Incorrect boundary condition',
                    'explanation': 'This loop condition may skip the final element. Use <= instead of <.'
                })
        
        # Check for incorrect mid calculation
        if 'mid' in code and '//' in code:
            if not re.search(r'mid\s*=\s*\w+\s*\+\s*\(\w+\s*-\s*\w+\)\s*//\s*2', code):
                if re.search(r'mid\s*=\s*\(\w+\s*\+\s*\w+\)\s*//\s*2', code):
                    gaps.append({
                        'concept': 'Binary Search',
                        'issue': 'Potential integer overflow',
                        'explanation': 'Using (low + high) // 2 can cause overflow. Use low + (high - low) // 2 instead.'
                    })
    
    # Bubble Sort detection
    if 'bubble' in code.lower() or (re.search(r'for.*range.*len', code) and 'swap' in code.lower()):
        # Check for missing optimization flag
        if not 'swapped' in code.lower() and 'for' in code:
            gaps.append({
                'concept': 'Bubble Sort',
                'issue': 'Missing optimization',
                'explanation': 'Consider using a swapped flag to exit early when array is sorted.'
            })
        
        # Check for incorrect range
        if re.search(r'range\(len\(\w+\)\)', code) and code.count('range(len') > 1:
            if not re.search(r'range\(len\(\w+\)\s*-\s*\w+', code):
                gaps.append({
                    'concept': 'Bubble Sort',
                    'issue': 'Inefficient iteration',
                    'explanation': 'Inner loop should reduce range on each pass to avoid redundant comparisons.'
                })
    
    # BFS detection
    if 'bfs' in code.lower() or 'breadth' in code.lower() or ('queue' in code.lower() and 'graph' in code.lower()):
        # Check for missing visited set
        if not re.search(r'visited\s*=', code) and not 'visited' in code:
            gaps.append({
                'concept': 'Breadth First Search',
                'issue': 'Missing visited set',
                'explanation': 'BFS requires a visited set to avoid processing nodes multiple times and prevent infinite loops.'
            })
        
        # Check for queue usage
        if 'queue' not in code.lower() and 'deque' not in code.lower():
            gaps.append({
                'concept': 'Breadth First Search',
                'issue': 'Missing queue data structure',
                'explanation': 'BFS requires a queue (FIFO) to process nodes level by level.'
            })
    
    return gaps
