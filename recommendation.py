def get_recommendations(gap):
    """Generate learning recommendations based on detected gaps."""
    
    recommendations = {
        'Binary Search': {
            'Incorrect boundary condition': {
                'topic': 'Binary Search Edge Cases',
                'problem': 'Search in Rotated Sorted Array (LeetCode 33)',
                'resource': 'Study how boundary conditions affect search space in binary search'
            },
            'Potential integer overflow': {
                'topic': 'Binary Search Implementation Details',
                'problem': 'Find First and Last Position of Element (LeetCode 34)',
                'resource': 'Learn safe mid-point calculation techniques'
            }
        },
        'Bubble Sort': {
            'Missing optimization': {
                'topic': 'Sorting Algorithm Optimization',
                'problem': 'Sort Colors (LeetCode 75) - Practice optimized sorting',
                'resource': 'Study early termination conditions in sorting algorithms'
            },
            'Inefficient iteration': {
                'topic': 'Bubble Sort Time Complexity',
                'problem': 'Sort an Array (LeetCode 912) - Compare different sorting approaches',
                'resource': 'Understand how to reduce unnecessary comparisons in bubble sort'
            }
        },
        'Breadth First Search': {
            'Missing visited set': {
                'topic': 'Graph Traversal Fundamentals',
                'problem': 'Number of Islands (LeetCode 200)',
                'resource': 'Learn why visited tracking is crucial in graph algorithms'
            },
            'Missing queue data structure': {
                'topic': 'BFS Implementation',
                'problem': 'Binary Tree Level Order Traversal (LeetCode 102)',
                'resource': 'Master queue-based level-by-level traversal'
            }
        }
    }
    
    concept = gap['concept']
    issue = gap['issue']
    
    if concept in recommendations and issue in recommendations[concept]:
        return recommendations[concept][issue]
    
    # Default recommendation
    return {
        'topic': concept,
        'problem': 'Practice more problems related to ' + concept,
        'resource': 'Review the fundamentals of ' + concept
    }
