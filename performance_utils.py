"""
Performance Optimization Utilities
Debouncing, caching helpers, and performance monitoring
"""

import time
import streamlit as st
from functools import wraps
import hashlib

def debounce_check(key, delay=0.8):
    """
    Check if enough time has passed since last edit to trigger analysis.
    
    Args:
        key: Unique key for this debounce check
        delay: Delay in seconds (default 0.8)
    
    Returns:
        Boolean indicating if analysis should run
    """
    current_time = time.time()
    last_time_key = f"{key}_last_time"
    
    # Initialize if not exists
    if last_time_key not in st.session_state:
        st.session_state[last_time_key] = 0
    
    # Check if enough time has passed
    time_since_last = current_time - st.session_state[last_time_key]
    
    if time_since_last >= delay:
        st.session_state[last_time_key] = current_time
        return True
    
    return False

def get_code_hash(code):
    """
    Generate hash of code for caching purposes.
    
    Args:
        code: Code string
    
    Returns:
        Hash string
    """
    return hashlib.md5(code.encode()).hexdigest()

def should_run_analysis(code, key="main_analysis"):
    """
    Determine if analysis should run based on code changes and debouncing.
    
    Args:
        code: Current code string
        key: Unique key for this analysis
    
    Returns:
        Boolean indicating if analysis should run
    """
    if not code or not code.strip():
        return False
    
    # Get hash of current code
    current_hash = get_code_hash(code)
    hash_key = f"{key}_hash"
    
    # Check if code has changed
    if hash_key in st.session_state:
        if st.session_state[hash_key] == current_hash:
            # Code hasn't changed, no need to rerun
            return False
    
    # Check debounce
    if not debounce_check(key):
        return False
    
    # Update hash
    st.session_state[hash_key] = current_hash
    return True

def cache_result(key, value):
    """
    Cache a result in session state.
    
    Args:
        key: Cache key
        value: Value to cache
    """
    cache_key = f"cache_{key}"
    st.session_state[cache_key] = value

def get_cached_result(key):
    """
    Get cached result from session state.
    
    Args:
        key: Cache key
    
    Returns:
        Cached value or None
    """
    cache_key = f"cache_{key}"
    return st.session_state.get(cache_key)

def log_activity_once(activity_type, details, tracker_func):
    """
    Log activity only once per unique event.
    
    Args:
        activity_type: Type of activity
        details: Activity details
        tracker_func: Function to call for logging
    """
    log_key = f"logged_{activity_type}_{details}"
    
    if log_key not in st.session_state:
        tracker_func(activity_type, details)
        st.session_state[log_key] = True

def limit_code_size(code, max_chars=1000):
    """
    Limit code size for analysis to prevent performance issues.
    
    Args:
        code: Code string
        max_chars: Maximum characters to analyze
    
    Returns:
        Limited code string
    """
    if len(code) > max_chars:
        return code[:max_chars]
    return code

class PerformanceMonitor:
    """Monitor and track performance metrics."""
    
    def __init__(self):
        if 'perf_metrics' not in st.session_state:
            st.session_state.perf_metrics = {}
    
    def start_timer(self, operation):
        """Start timing an operation."""
        key = f"timer_{operation}"
        st.session_state[key] = time.time()
    
    def end_timer(self, operation):
        """End timing and record duration."""
        key = f"timer_{operation}"
        if key in st.session_state:
            duration = time.time() - st.session_state[key]
            st.session_state.perf_metrics[operation] = duration
            return duration
        return 0
    
    def get_metrics(self):
        """Get all performance metrics."""
        return st.session_state.perf_metrics
