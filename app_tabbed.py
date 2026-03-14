"""
AlgoMentor AI - Professional Tab-Based UI
Clean, organized dashboard layout with tab navigation
"""

import streamlit as st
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
from ui_layout import apply_custom_css

# Page configuration
st.set_page_config(
    page_title="AlgoMentor AI - Professional Dashboard",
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

# ============================================================================
# TOP HEADER
# ============================================================================
st.markdown("""
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            padding: 1.5rem; border-radius: 10px; margin-bottom: 2rem; 
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);">
    <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 700;">
        🎓 AlgoMentor AI
    </h1>
    <p style="color: rgba(255, 255, 255, 0.9); margin: 0.5rem 0 0 0; font-size: 1rem;">
        Real-Time Interactive Algorithm Learning Platform
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR - Settings & Configuration
# ============================================================================
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    
    # Interview Mode Toggle
    interview_mode = st.checkbox(
        "🎯 Enable Interview Training Mode",
        value=st.session_state.interview_mode,
        help="Test your understanding by predicting algorithm steps"
    )
    st.session_state.interview_mode = interview_mode
    
    if interview_mode:
        st.info("💡 Prediction mode active!")
    
    st.divider()
    
    # Performance Stats
    st.markdown("### 📊 Session Stats")
    summary = get_session_summary()
    st.metric("Activities", summary['total_activities'])
    st.metric("Algorithms Detected", summary['algorithms_detected'])
    st.metric("Predictions Made", summary['predictions_made'])
    
    if summary['predictions_made'] > 0:
        accuracy = (summary['predictions_correct'] / summary['predictions_made']) * 100
        st.metric("Prediction Accuracy", f"{accuracy:.0f}%")
    
    st.divider()
    
    # Performance Metrics (Debug)
    if st.checkbox("Show Performance Metrics", value=False):
        metrics = perf.get_metrics()
        if metrics:
            st.caption("⚡ Performance:")
            for op, duration in metrics.items():
                st.caption(f"{op}: {duration:.3f}s")

# ============================================================================
# MAIN NAVIGATION TABS
# ============================================================================
tab1, tab2, tab3 = st.tabs(["💻 Code Lab", "📊 Visualization", "📚 Learning Dashboard"])

# Parse inputs once (used across tabs)
array_input_default = "1,3,5,7,9,11,13"
target_input_default = "7"

# ============================================================================
# TAB 1 - CODE LAB
# ============================================================================
with tab1:
    st.markdown("### Code Lab")
    st.caption("Write your algorithm code and get real-time analysis")
    
    # Two-column layout
    editor_col, analysis_col = st.columns([7, 3])
    
    # LEFT COLUMN - Code Editor (70%)
    with editor_col:
        st.markdown("#### 📝 Code Editor")
        
        # Input parameters
        param_col1, param_col2 = st.columns(2)
        with param_col1:
            array_input = st.text_input(
                "Array (comma-separated)",
                array_input_default,
                key="array_input",
                help="Test data for your algorithm"
            )
        with param_col2:
            target_input = st.text_input(
                "Target Value",
                target_input_default,
                key="target_input",
                help="Value to search for"
            )
        
        # Code editor
        code_input = st.text_area(
            "Python Code",
            height=400,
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
    
    # Parse inputs
    try:
        array = [int(x.strip()) for x in array_input.split(",")]
        target = int(target_input)
    except:
        array = [1, 3, 5, 7, 9, 11, 13]
        target = 7
    
    # Run analysis
    analysis_results = None
    
    if code_input.strip():
        code_to_analyze = limit_code_size(code_input, max_chars=1000)
        
        if should_run_analysis(code_to_analyze, key="main_analysis"):
            perf.start_timer("full_analysis")
            analysis_results = run_optimized_analysis(code_to_analyze, array, target)
            st.session_state.last_analysis_results = analysis_results
            perf.end_timer("full_analysis")
            
            if analysis_results and analysis_results['algo_type']:
                algo_name_map = {
                    'binary_search': 'Binary Search',
                    'bubble_sort': 'Bubble Sort',
                    'bfs': 'Breadth First Search'
                }
                detected_algo = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
                log_activity_once("algorithm_detected", f"{detected_algo} detected", log_activity)
        else:
            analysis_results = st.session_state.last_analysis_results
    else:
        st.session_state.last_analysis_results = None
    
    # RIGHT COLUMN - Analysis Dashboard (30%)
    with analysis_col:
        st.markdown("#### 📊 Analysis Dashboard")
        
        if analysis_results:
            # Algorithm Detection
            if analysis_results['algo_type']:
                algo_name_map = {
                    'binary_search': 'Binary Search',
                    'bubble_sort': 'Bubble Sort',
                    'bfs': 'Breadth First Search'
                }
                detected_algo = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
                
                st.success(f"🔍 **{detected_algo}** Detected")
                
                # Complexity Analysis
                if analysis_results['complexity']:
                    with st.container():
                        st.markdown("**⚡ Complexity**")
                        col_time, col_space = st.columns(2)
                        with col_time:
                            st.metric("Time", analysis_results['complexity']['time_complexity'])
                        with col_space:
                            st.metric("Space", analysis_results['complexity']['space_complexity'])
                        
                        rating = analysis_results['complexity']['rating']
                        emoji = analysis_results['complexity']['emoji']
                        st.info(f"{emoji} **{rating}**")
            else:
                st.info("💭 Keep typing...")
            
            # Concept Gaps
            if analysis_results['gaps']:
                st.markdown("**⚠️ Concept Gaps**")
                for gap in analysis_results['gaps']:
                    with st.expander(f"🔴 {gap['issue']}", expanded=True):
                        st.error(f"**{gap['concept']}**")
                        st.caption(gap['explanation'])
                
                # AI Explanation
                if analysis_results['explanation']:
                    with st.expander("🤖 AI Explanation"):
                        st.markdown(analysis_results['explanation'])
            elif len(code_input.strip()) > 30:
                st.success("✅ No gaps detected!")
        elif code_input.strip():
            st.info("⏳ Analyzing...")
        else:
            st.info("👋 Start typing to see analysis")

# ============================================================================
# TAB 2 - VISUALIZATION
# ============================================================================
with tab2:
    st.markdown("### Algorithm Visualization")
    st.caption("Step-by-step execution timeline")
    
    if analysis_results and analysis_results['algo_type'] and analysis_results['simulation']:
        simulation_steps = analysis_results['simulation']
        
        # Interview Mode
        if st.session_state.interview_mode and len(simulation_steps) > 1:
            st.info("🎯 **Interview Mode Active** - Predict each step before revealing!")
            
            current_idx = st.session_state.current_step_index
            
            if current_idx < len(simulation_steps):
                current_step = simulation_steps[current_idx]
                
                # Display current step
                st.markdown(f"### Step {current_step.get('step', current_idx + 1)}")
                
                with st.container():
                    if 'low' in current_step and 'high' in current_step:
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Low", current_step['low'])
                        with col2:
                            st.metric("High", current_step['high'])
                        with col3:
                            st.metric("Mid", current_step.get('mid', '?'))
                        with col4:
                            st.metric("Value", current_step.get('value', '?'))
                        
                        # Array visualization
                        arr = current_step['array']
                        low, mid, high = current_step['low'], current_step.get('mid', 0), current_step['high']
                        
                        array_display = "**Array:** `["
                        for i, val in enumerate(arr):
                            if i == mid:
                                array_display += f" **{val}** "
                            elif low <= i <= high:
                                array_display += f" {val} "
                            else:
                                array_display += f" ~~{val}~~ "
                        array_display += "]`"
                        st.markdown(array_display)
                        st.markdown(f"{'&nbsp;' * (12 + sum(len(str(arr[j])) + 3 for j in range(mid)))}↑ mid")
                    
                    elif 'array' in current_step:
                        st.code(f"Array: {current_step['array']}")
                
                # Prediction question
                if not st.session_state.prediction_answered and current_idx < len(simulation_steps) - 1:
                    question = generate_prediction_question(current_step, analysis_results['algo_type'])
                    
                    if question:
                        st.markdown("---")
                        st.markdown("#### 🤔 Prediction Challenge")
                        st.warning(question['text'])
                        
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
                                log_activity("prediction_correct", "Correct!")
                            else:
                                st.error(feedback["message"])
                                log_activity("prediction_incorrect", "Incorrect")
                            
                            st.info(feedback["explanation"])
                            st.session_state.prediction_answered = True
                            st.rerun()
                
                # Navigation
                st.markdown("---")
                col_nav1, col_nav2, col_nav3 = st.columns(3)
                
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
                
                with col_nav3:
                    st.caption(f"Step {current_idx + 1} of {len(simulation_steps)}")
            
            else:
                st.success("🎉 Simulation Complete!")
                if st.button("🔄 Restart Simulation"):
                    st.session_state.current_step_index = 0
                    st.session_state.prediction_answered = False
                    st.rerun()
        
        else:
            # Normal Mode - Full Timeline
            viz_col1, viz_col2 = st.columns([2, 1])
            
            with viz_col1:
                st.markdown("#### Timeline")
                
                for step_data in simulation_steps[:15]:  # Limit to 15 steps
                    step_num = step_data.get('step', 0)
                    
                    with st.container():
                        if 'low' in step_data and 'high' in step_data and 'mid' in step_data:
                            st.markdown(f"""
                            <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; 
                                        margin-bottom: 0.5rem; border-left: 3px solid #667eea;">
                                <strong style="color: #667eea;">Step {step_num}</strong><br>
                                <code>low={step_data['low']}, high={step_data['high']}, mid={step_data['mid']}, value={step_data['value']}</code>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        elif 'action' in step_data:
                            action = step_data['action']
                            message = step_data.get('message', '')
                            
                            if action == 'FOUND':
                                st.success(f"**Step {step_num}:** ✅ {message}")
                            elif action == 'NOT FOUND':
                                st.error(f"**Step {step_num}:** ❌ {message}")
                            else:
                                st.markdown(f"""
                                <div style="background: #f8fafc; padding: 1rem; border-radius: 6px; 
                                            margin-bottom: 0.5rem; border-left: 3px solid #667eea;">
                                    <strong style="color: #667eea;">Step {step_num}</strong><br>
                                    {action}: {message}
                                </div>
                                """, unsafe_allow_html=True)
            
            with viz_col2:
                st.markdown("#### Chart")
                viz_result = visualize_algorithm(code_input, array, target)
                if viz_result:
                    st.pyplot(viz_result)
    
    elif code_input.strip() and len(code_input.strip()) > 30:
        st.info("⏳ Waiting for analysis...")
    else:
        st.info("💡 Write algorithm code in the Code Lab to see visualization")

# ============================================================================
# TAB 3 - LEARNING DASHBOARD
# ============================================================================
with tab3:
    st.markdown("### Learning Dashboard")
    st.caption("Track your progress and learning journey")
    
    # Progress Metrics
    st.markdown("#### 📊 Progress Metrics")
    stats = get_learning_statistics()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("✅ Completed", stats["algorithms_completed"])
    with col2:
        st.metric("🔄 Need Practice", stats["algorithms_need_practice"])
    with col3:
        st.metric("📈 Completion Rate", f"{stats['completion_rate']}%")
    
    st.divider()
    
    # Learning Path
    col_path1, col_path2 = st.columns(2)
    
    with col_path1:
        st.markdown("#### 🎯 Learning Path")
        
        learning_path = generate_learning_path()
        
        if learning_path["completed"]:
            st.success("**Completed**")
            for algo in learning_path["completed"]:
                st.markdown(f"✅ {algo}")
        
        if learning_path["needs_practice"]:
            st.warning("**Needs Practice**")
            for algo in learning_path["needs_practice"]:
                st.markdown(f"🔄 {algo}")
        
        if not learning_path["completed"] and not learning_path["needs_practice"]:
            st.info("Start coding to build your learning path!")
    
    with col_path2:
        st.markdown("#### 📌 Recommended Next")
        
        if learning_path["recommended"]:
            for algo in learning_path["recommended"][:5]:
                st.markdown(f"📌 {algo}")
        else:
            st.info("Complete current algorithms to see recommendations")
        
        # Next recommendation
        st.markdown("---")
        next_rec = get_next_recommendation()
        if next_rec["priority"] == "high":
            st.warning(f"**Priority:** {next_rec['algorithm']}")
        elif next_rec["priority"] == "medium":
            st.info(f"**Next:** {next_rec['algorithm']}")
        else:
            st.success(f"**Explore:** {next_rec['algorithm']}")
        st.caption(next_rec["reason"])
    
    st.divider()
    
    # Recent Activity
    st.markdown("#### 📜 Recent Activity")
    
    activities = get_recent_activities(limit=10)
    
    if activities:
        for activity in reversed(activities):
            timestamp = activity["timestamp"].strftime("%H:%M:%S")
            icon = activity["icon"]
            details = activity["details"]
            
            st.markdown(f"""
            <div style="padding: 0.75rem; border-bottom: 1px solid #e5e7eb; font-size: 0.9rem;">
                {icon} <strong>{details}</strong> 
                <span style="color: #94a3b8;">• {timestamp}</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No activities yet. Start coding to see your learning journey!")
    
    st.divider()
    
    # Save Progress Button
    st.markdown("#### 💾 Save Progress")
    
    if st.button("Save Current Progress", type="primary", use_container_width=True):
        if analysis_results and analysis_results['algo_type']:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            algo_name = algo_name_map.get(analysis_results['algo_type'], 'Unknown')
            
            has_gaps = len(analysis_results['gaps']) > 0
            update_progress(algo_name, has_gaps, analysis_results['gaps'])
            
            log_activity("progress_saved", f"{algo_name} saved")
            
            if has_gaps:
                st.warning(f"✏️ {algo_name} marked as 'Needs Practice'")
            else:
                st.success(f"🎉 {algo_name} marked as 'Completed'!")
            
            st.rerun()
        else:
            st.warning("Please write some code in the Code Lab first!")

# Footer
st.markdown("---")
st.caption("⚡ AlgoMentor AI - Professional Tab-Based Dashboard | Optimized for Real-Time Performance")
