"""
Optimized Analysis Pipeline
Cached versions of expensive operations
"""

import streamlit as st
from gap_detector import detect_gaps
from algorithm_simulator import simulate_algorithm, detect_algorithm_type
from ai_explainer import generate_explanation
from recommendation import get_recommendations
from complexity_analyzer import get_complexity_analysis, format_complexity_display
from performance_utils import get_code_hash

@st.cache_data(show_spinner=False, ttl=300)
def cached_detect_algorithm(code_hash, code):
    """
    Cached algorithm detection.
    
    Args:
        code_hash: Hash of code for cache key
        code: Actual code to analyze
    
    Returns:
        Detected algorithm type
    """
    return detect_algorithm_type(code)

@st.cache_data(show_spinner=False, ttl=300)
def cached_detect_gaps(code_hash, code):
    """
    Cached concept gap detection.
    
    Args:
        code_hash: Hash of code for cache key
        code: Actual code to analyze
    
    Returns:
        List of detected gaps
    """
    return detect_gaps(code)

@st.cache_data(show_spinner=False, ttl=300)
def cached_simulate_algorithm(code_hash, code, array_tuple, target):
    """
    Cached algorithm simulation.
    
    Args:
        code_hash: Hash of code for cache key
        code: Actual code
        array_tuple: Array as tuple (for hashability)
        target: Target value
    
    Returns:
        Simulation steps
    """
    array = list(array_tuple)
    return simulate_algorithm(code, array, target)

@st.cache_data(show_spinner=False, ttl=300)
def cached_get_explanation(gap_concept, gap_issue):
    """
    Cached AI explanation.
    
    Args:
        gap_concept: Concept name
        gap_issue: Issue description
    
    Returns:
        Explanation text
    """
    gap = {'concept': gap_concept, 'issue': gap_issue}
    return generate_explanation(gap)

@st.cache_data(show_spinner=False, ttl=300)
def cached_get_recommendations(gap_concept, gap_issue):
    """
    Cached recommendations.
    
    Args:
        gap_concept: Concept name
        gap_issue: Issue description
    
    Returns:
        Recommendations dictionary
    """
    gap = {'concept': gap_concept, 'issue': gap_issue}
    return get_recommendations(gap)

@st.cache_data(show_spinner=False, ttl=300)
def cached_get_complexity(algo_type):
    """
    Cached complexity analysis.
    
    Args:
        algo_type: Algorithm type
    
    Returns:
        Complexity information
    """
    complexity = get_complexity_analysis(algo_type)
    if complexity:
        return format_complexity_display(complexity)
    return None

def run_optimized_analysis(code, array, target):
    """
    Run optimized analysis pipeline with caching.
    
    Args:
        code: Code to analyze
        array: Input array
        target: Target value
    
    Returns:
        Dictionary with all analysis results
    """
    if not code or not code.strip():
        return None
    
    # Generate hash for caching
    code_hash = get_code_hash(code)
    
    # Run cached operations
    results = {
        'algo_type': None,
        'gaps': [],
        'simulation': [],
        'complexity': None,
        'explanation': None,
        'recommendations': None
    }
    
    # Algorithm detection (fast, always run)
    results['algo_type'] = cached_detect_algorithm(code_hash, code)
    
    # Only continue if we have enough code
    if len(code.strip()) < 30:
        return results
    
    # Concept gap detection
    results['gaps'] = cached_detect_gaps(code_hash, code)
    
    # Complexity analysis (only if algorithm detected)
    if results['algo_type']:
        results['complexity'] = cached_get_complexity(results['algo_type'])
        
        # Simulation (only if algorithm detected)
        try:
            array_tuple = tuple(array)
            results['simulation'] = cached_simulate_algorithm(
                code_hash, code, array_tuple, target
            )
        except:
            results['simulation'] = []
    
    # AI explanation (only if gaps found)
    if results['gaps']:
        first_gap = results['gaps'][0]
        results['explanation'] = cached_get_explanation(
            first_gap['concept'],
            first_gap['issue']
        )
        results['recommendations'] = cached_get_recommendations(
            first_gap['concept'],
            first_gap['issue']
        )
    
    return results
