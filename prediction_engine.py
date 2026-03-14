"""
Prediction Engine Module
Interactive interview mode for algorithm learning
"""

def generate_prediction_question(step_data, algorithm_type):
    """
    Generate a prediction question based on current algorithm state.
    
    Args:
        step_data: Current step information from simulation
        algorithm_type: Type of algorithm being simulated
    
    Returns:
        Dictionary with question and answer options
    """
    if algorithm_type == "binary_search":
        return generate_binary_search_question(step_data)
    elif algorithm_type == "bubble_sort":
        return generate_bubble_sort_question(step_data)
    elif algorithm_type == "bfs":
        return generate_bfs_question(step_data)
    
    return None

def generate_binary_search_question(step_data):
    """Generate prediction question for binary search."""
    if 'low' in step_data and 'high' in step_data and 'mid' in step_data:
        value = step_data.get('value')
        target = step_data.get('array', [7])[step_data.get('mid', 0)]
        
        # Determine correct answer based on comparison
        if 'comparison' in step_data:
            comparison = step_data['comparison']
            
            question = {
                "text": f"Current state: low={step_data['low']}, high={step_data['high']}, mid={step_data['mid']}, value={value}\n\nWhat should happen next?",
                "options": [
                    "Search left half (high = mid - 1)",
                    "Search right half (low = mid + 1)",
                    "Target found at mid",
                    "Target not in array"
                ],
                "correct_index": None,
                "explanation": ""
            }
            
            # Determine correct answer (simplified logic)
            if value == target:
                question["correct_index"] = 2
                question["explanation"] = f"The value at mid ({value}) equals the target, so we found it!"
            elif value < target:
                question["correct_index"] = 1
                question["explanation"] = f"The value at mid ({value}) is less than target, so search the right half."
            else:
                question["correct_index"] = 0
                question["explanation"] = f"The value at mid ({value}) is greater than target, so search the left half."
            
            return question
    
    return None

def generate_bubble_sort_question(step_data):
    """Generate prediction question for bubble sort."""
    if step_data.get('action') == 'COMPARE':
        value1 = step_data.get('value1')
        value2 = step_data.get('value2')
        
        question = {
            "text": f"Comparing arr[{step_data['index1']}]={value1} and arr[{step_data['index2']}]={value2}\n\nWhat should happen next?",
            "options": [
                f"Swap {value1} and {value2}",
                f"Keep {value1} and {value2} in current positions",
                "Move to next comparison",
                "End the pass"
            ],
            "correct_index": 0 if value1 > value2 else 1,
            "explanation": f"Since {value1} {'>' if value1 > value2 else '<='} {value2}, we should {'swap them' if value1 > value2 else 'keep them in place'}."
        }
        
        return question
    
    return None

def generate_bfs_question(step_data):
    """Generate prediction question for BFS."""
    if step_data.get('action') == 'DEQUEUE':
        node = step_data.get('node')
        
        question = {
            "text": f"Current node: {node}\n\nWhat should happen next?",
            "options": [
                f"Visit all neighbors of {node}",
                f"Mark {node} as visited",
                "Move to next node in queue",
                "End traversal"
            ],
            "correct_index": 0,
            "explanation": f"After dequeuing {node}, we should visit all its unvisited neighbors and add them to the queue."
        }
        
        return question
    
    return None

def check_prediction(user_answer_index, correct_index):
    """
    Check if user's prediction is correct.
    
    Args:
        user_answer_index: Index of user's selected answer
        correct_index: Index of correct answer
    
    Returns:
        Boolean indicating if answer is correct
    """
    return user_answer_index == correct_index

def get_feedback(is_correct, explanation):
    """
    Get feedback message based on correctness.
    
    Args:
        is_correct: Boolean indicating if answer was correct
        explanation: Explanation text
    
    Returns:
        Dictionary with feedback information
    """
    if is_correct:
        return {
            "message": "🎉 Correct! Great job!",
            "type": "success",
            "explanation": explanation
        }
    else:
        return {
            "message": "❌ Not quite right. Let's learn from this!",
            "type": "error",
            "explanation": explanation
        }
