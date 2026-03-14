"""
AlgoMentor AI - Optimized Performance Version
Real-time responsive with <1 second latency
"""

import streamlit as st
import time
from visualizer import visualize_algorithm
from learning_tracker import (
    update_progress, 
    generate_learning_path, 
    get_learning_statistics,
    get_next_recommendation
)

# Optimized modules
from optimized_pipeline import run_optimized_analysis
from performance_utils import (
    should_run_analysis,
    limit_code_size,
    log_activity_once,
    PerformanceMonitor
)
from prediction_engine import generate_prediction_question, check_prediction, get_feedback
from activity_tracker import log_activity, get_recent_activities, get_session_summary
from ui_layout import (
    apply_custom_css,
    render_header,
    render_algorithm_badge,
    render_complexity_card,
    render_gap_alert,
    render_timeline_step,
    render_activity_feed,
    render_prediction_quiz
)

# Page configuration
st.set_page_config(
    page_title="AlgoMentor AI - Optimized",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styling
apply_custom_css()

# Initialize session state
if 'interview_mode' not in st.session_state:
    st.session_state.interview_mode = False
if 'current_step_index' not in st.session_state:
    st.session_state.current_step_index = 0
if 'prediction_answered' not in st.session_state:
    st.session_state.prediction_answered = False
if 'last_analysis_results' not in st.session_state:
    st.session_state.last_analysis_results = None

# Performance monitor
perf = PerformanceMonitor()

# Render header
render_header()

# Sidebar - Learning Progress & Settings
with st.sidebar:
    st.markdown('<div class="panel-header">📊 Learning Dashboard</div>', unsafe_allow_html=True)
    
    # Statistics (cached in learning_tracker)
    stats = get_learning_statistics()
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("✅ Completed", stats["algorithms_completed"])
    with col2:
        st.metric("🔄 Practice", stats["algorithms_need_practice"])
    
    st.metric("📈 Completion Rate", f"{stats['completion_rate']}%")
    
    st.markdown("---")
    
    # Learning Path
    st.markdown('<div class="panel-header">🎯 Learning Path</div>', unsafe_allow_html=True)
    
    learning_path = generate_learning_path()
    
    if learning_path["completed"]:
        st.success("**Completed**")
        for algo in learning_path["completed"]:
            st.markdown(f"✅ {algo}")
    
    if learning_path["needs_practice"]:
        st.warning("**Needs Practice**")
        for algo in learning_path["needs_practice"]:
            st.markdown(f"🔄 {algo}")
    
    if learning_path["recommended"]:
        st.info("**Recommended Next**")
        for algo in learning_path["recommended"]:
            st.markdown(f"📌 {algo}")
    
    st.markdown("---")
    
    # Interview Mode Toggle
    st.markdown('<div class="panel-header">⚙️ Settings</div>', unsafe_allow_html=True)
    
    interview_mode = st.checkbox(
        "🎯 Enable Interview Training Mode",
        value=st.session_state.interview_mode,
        help="Test your understanding by predicting algorithm steps"
    )
    st.session_state.interview_mode = interview_mode
    
    if interview_mode:
        st.info("💡 Predict each step before seeing the answer!")
    
    st.markdown("---")
    
    # Activity Feed
    activities = get_recent_activities(limit=8)
    render_activity_feed(activities)
    
    # Session Summary
    st.markdown("---")
    summary = get_session_summary()
    st.caption(f"📊 Session: {summary['total_activities']} activities")
    
    # Performance metrics (debug mode)
    if st.checkbox("Show Performance Metrics", value=False):
        metrics = perf.get_metrics()
        if metrics:
            st.caption("⚡ Performance:")
            for op, duration in metrics.items():
                st.caption(f"{op}: {duration:.3f}s")

# Main Layout - Two Columns
left_col, right_col = st.columns([7, 3])

# LEFT PANEL - Code Editor (70%)
with left_col:
    st.markdown('<div class="panel-header">💻 Code Editor</div>', unsafe_allow_html=True)
    st.caption("⚡ Optimized for real-time analysis (<1s response)")
    
    # Input parameters
    param_col1, param_col2 = st.columns(2)
    with param_col1:
        array_input = st.text_input(
            "Array (comma-separated)",
            "1,3,5,7,9,11,13",
            key="array_input",
            help="Test data for your algorithm"
        )
    with param_col2:
        target_input = st.text_input(
            "Target Value",
            "7",
            key="target_input",
            help="Value to search for"
        )
    
    # Code editor
    code_input = st.text_area(
        "Python Code",
        height=350,
        placeholder="""def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = low + (high - low) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1""",
        key="code_editor",
        help="Write or paste your algorithm code here"
    )

# Parse inputs once
try:
    array = [int(x.strip()) for x in array_input.split(",")]
    target = int(target_input)
except:
    array = [1, 3, 5, 7, 9, 11, 13]
    target = 7

# OPTIMIZED ANALYSIS - Only run when needed
analysis_results = None

if code_input.strip():
    # Limit code size for performance
    code_to_analyze = limit_code_size(code_input, max_chars=1000)
    
    # Check if we should run analysis (debouncing + change detection)
    if should_run_analysis(code_to_analyze, key="main_analysis"):
        perf.start_timer("full_analysis")
        
        # Run optimized pipeline with caching
        analysis_results = run_optimized_analysis(code_to_analyze, array, target)
        
        # Cache results in session state
        st.session_state.last_analysis_results = analysis_results
        
        perf.end_timer("full_analysis")
        
        # Log activities (only once per unique event)
        if analysis_results and analysis_results['algo_type']:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            detected_algo = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
            log_activity_once(
                "algorithm_detected",
                f"{detected_algo} detected",
                log_activity
            )
    else:
        # Use cached results
        analysis_results = st.session_state.last_analysis_results
else:
    # Clear cache when editor is empty
    st.session_state.last_analysis_results = None

# RIGHT PANEL - Analysis Dashboard (30%)
with right_col:
    st.markdown('<div class="panel-header">📊 Analysis Dashboard</div>', unsafe_allow_html=True)
    
    if analysis_results:
        # Algorithm Detection
        if analysis_results['algo_type']:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            detected_algo = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
            
            render_algorithm_badge(detected_algo)
            
            # Complexity Analysis
            if analysis_results['complexity']:
                render_complexity_card(analysis_results['complexity'])
        else:
            st.info("💭 Keep typing... Waiting for algorithm detection")
        
        # Concept Gap Detection
        if analysis_results['gaps']:
            st.markdown('<div class="panel-header">⚠️ Concept Gaps</div>', unsafe_allow_html=True)
            for gap in analysis_results['gaps']:
                render_gap_alert(gap)
            
            # AI Explanation
            if analysis_results['explanation']:
                with st.expander("🤖 AI Explanation", expanded=True):
                    st.markdown(analysis_results['explanation'])
        elif len(code_input.strip()) > 30:
            st.success("✅ No concept gaps detected!")
    elif code_input.strip():
        st.info("⏳ Analyzing... (debounced for performance)")
    else:
        st.info("👋 Start typing to see live analysis")

# BOTTOM PANEL - Visualization Timeline
st.markdown("---")
st.markdown('<div class="panel-header">🔄 Algorithm Visualization Timeline</div>', unsafe_allow_html=True)

if analysis_results and analysis_results['algo_type'] and analysis_results['simulation']:
    simulation_steps = analysis_results['simulation']
    
    # Interview Mode Logic
    if st.session_state.interview_mode and len(simulation_steps) > 1:
        st.info("🎯 **Interview Mode Active** - Predict each step!")
        
        current_idx = st.session_state.current_step_index
        
        if current_idx < len(simulation_steps):
            current_step = simulation_steps[current_idx]
            
            # Show current state
            st.markdown(f"### Step {current_step.get('step', current_idx + 1)}")
            
            # Display step details
            if 'low' in current_step and 'high' in current_step:
                st.code(f"low={current_step['low']}, high={current_step['high']}, mid={current_step.get('mid', '?')}, value={current_step.get('value', '?')}")
            elif 'array' in current_step:
                st.code(f"Array: {current_step['array']}")
            
            # Generate prediction question
            if not st.session_state.prediction_answered and current_idx < len(simulation_steps) - 1:
                question = generate_prediction_question(current_step, analysis_results['algo_type'])
                
                if question:
                    render_prediction_quiz(question)
                    
                    user_answer = st.radio(
                        "Your prediction:",
                        question["options"],
                        key=f"prediction_{current_idx}"
                    )
                    
                    if st.button("Submit Prediction", type="primary"):
                        selected_idx = question["options"].index(user_answer)
                        is_correct = check_prediction(selected_idx, question["correct_index"])
                        feedback = get_feedback(is_correct, question["explanation"])
                        
                        if is_correct:
                            st.success(feedback["message"])
                            log_activity("prediction_correct", "Correct prediction!")
                        else:
                            st.error(feedback["message"])
                            log_activity("prediction_incorrect", "Incorrect prediction")
                        
                        st.info(feedback["explanation"])
                        st.session_state.prediction_answered = True
            
            # Navigation buttons
            col_nav1, col_nav2 = st.columns(2)
            with col_nav1:
                if st.session_state.prediction_answered or current_idx == len(simulation_steps) - 1:
                    if st.button("➡️ Next Step", use_container_width=True):
                        st.session_state.current_step_index += 1
                        st.session_state.prediction_answered = False
                        st.rerun()
            
            with col_nav2:
                if st.button("🔄 Reset", use_container_width=True):
                    st.session_state.current_step_index = 0
                    st.session_state.prediction_answered = False
                    st.rerun()
        else:
            st.success("🎉 Simulation Complete!")
            if st.button("🔄 Restart"):
                st.session_state.current_step_index = 0
                st.session_state.prediction_answered = False
                st.rerun()
    
    else:
        # Normal mode - show timeline
        viz_col1, viz_col2 = st.columns([2, 1])
        
        with viz_col1:
            # Timeline view (limit to 10 steps for performance)
            for step_data in simulation_steps[:10]:
                step_num = step_data.get('step', 0)
                
                if 'low' in step_data and 'high' in step_data and 'mid' in step_data:
                    step_text = f"low={step_data['low']}, high={step_data['high']}, mid={step_data['mid']}, value={step_data['value']}"
                    render_timeline_step(step_num, step_text)
                elif 'action' in step_data:
                    step_text = f"{step_data['action']}: {step_data.get('message', '')}"
                    render_timeline_step(step_num, step_text)
        
        with viz_col2:
            # Visualization chart (cached by matplotlib)
            viz_result = visualize_algorithm(code_input, array, target)
            if viz_result:
                st.pyplot(viz_result)
elif code_input.strip() and len(code_input.strip()) > 30:
    st.info("⏳ Waiting for analysis to complete...")
else:
    st.info("💡 Write algorithm code above to see step-by-step visualization")

# Save Progress Button
st.markdown("---")
col_save1, col_save2, col_save3 = st.columns([1, 1, 1])

with col_save2:
    if st.button("💾 Save Progress", type="primary", use_container_width=True):
        if analysis_results and analysis_results['algo_type']:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            algo_name = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
            
            has_gaps = len(analysis_results['gaps']) > 0
            update_progress(algo_name, has_gaps, analysis_results['gaps'])
            
            log_activity("progress_saved", f"{algo_name} progress saved")
            
            if has_gaps:
                st.warning(f"✏️ {algo_name} marked as 'Needs Practice'")
            else:
                st.success(f"🎉 {algo_name} marked as 'Completed'!")
            
            st.rerun()
        else:
            st.warning("Please write some code first!")

# Footer
st.markdown("---")
st.caption("⚡ AlgoMentor AI - Optimized for Real-Time Performance (<1s response)")
