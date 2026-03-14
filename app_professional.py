"""
AlgoMentor AI - Professional Version
Modern, interactive algorithm learning platform
"""

import streamlit as st
from gap_detector import detect_gaps
from visualizer import visualize_algorithm
from ai_explainer import generate_explanation
from recommendation import get_recommendations
from algorithm_simulator import simulate_algorithm, detect_algorithm_type
from learning_tracker import (
    update_progress, 
    generate_learning_path, 
    get_learning_statistics,
    get_recent_activity,
    get_next_recommendation
)

# New modules
from complexity_analyzer import get_complexity_analysis, format_complexity_display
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
    page_title="AlgoMentor AI - Professional",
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
if 'show_prediction' not in st.session_state:
    st.session_state.show_prediction = False
if 'prediction_answered' not in st.session_state:
    st.session_state.prediction_answered = False

# Render header
render_header()

# Sidebar - Learning Progress & Settings
with st.sidebar:
    st.markdown('<div class="panel-header">📊 Learning Dashboard</div>', unsafe_allow_html=True)
    
    # Statistics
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
        st.info("💡 You'll be asked to predict each step before seeing the answer!")
    
    st.markdown("---")
    
    # Activity Feed
    activities = get_recent_activities(limit=8)
    render_activity_feed(activities)
    
    # Session Summary
    st.markdown("---")
    summary = get_session_summary()
    st.caption(f"📊 Session: {summary['total_activities']} activities")

# Main Layout - Two Columns
left_col, right_col = st.columns([7, 3])

# LEFT PANEL - Code Editor (70%)
with left_col:
    st.markdown('<div class="panel-header">💻 Code Editor</div>', unsafe_allow_html=True)
    st.caption("Type your algorithm code below. Analysis happens in real-time!")
    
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

# RIGHT PANEL - Analysis Dashboard (30%)
with right_col:
    st.markdown('<div class="panel-header">📊 Analysis Dashboard</div>', unsafe_allow_html=True)
    
    if code_input.strip():
        # Parse inputs
        try:
            array = [int(x.strip()) for x in array_input.split(",")]
            target = int(target_input)
        except:
            array = [1, 3, 5, 7, 9, 11, 13]
            target = 7
        
        # Algorithm Detection
        algo_type = detect_algorithm_type(code_input)
        
        if algo_type:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            detected_algo = algo_name_map.get(algo_type, 'Unknown')
            
            render_algorithm_badge(detected_algo)
            log_activity("algorithm_detected", f"{detected_algo} detected")
            
            # Complexity Analysis
            complexity = get_complexity_analysis(algo_type)
            if complexity:
                complexity_display = format_complexity_display(complexity)
                render_complexity_card(complexity_display)
        else:
            st.info("💭 Keep typing... Waiting for algorithm detection")
        
        # Concept Gap Detection
        if len(code_input.strip()) > 30:
            gaps = detect_gaps(code_input)
            
            if gaps:
                st.markdown('<div class="panel-header">⚠️ Concept Gaps</div>', unsafe_allow_html=True)
                for gap in gaps:
                    render_gap_alert(gap)
                    log_activity("gap_found", f"{gap['concept']}: {gap['issue']}")
                
                # AI Explanation
                with st.expander("🤖 AI Explanation", expanded=True):
                    explanation = generate_explanation(gaps[0])
                    st.markdown(explanation)
            else:
                st.success("✅ No concept gaps detected!")
                log_activity("gap_fixed", "Code looks good!")
    else:
        st.info("👋 Start typing to see live analysis")

# BOTTOM PANEL - Visualization Timeline
st.markdown("---")
st.markdown('<div class="panel-header">🔄 Algorithm Visualization Timeline</div>', unsafe_allow_html=True)

if code_input.strip() and len(code_input.strip()) > 30:
    try:
        array = [int(x.strip()) for x in array_input.split(",")]
        target = int(target_input)
    except:
        array = [1, 3, 5, 7, 9, 11, 13]
        target = 7
    
    algo_type = detect_algorithm_type(code_input)
    
    if algo_type:
        simulation_steps = simulate_algorithm(code_input, array, target)
        
        if simulation_steps:
            log_activity("simulation_started", f"Simulating {len(simulation_steps)} steps")
            
            # Interview Mode Logic
            if st.session_state.interview_mode and len(simulation_steps) > 1:
                st.info("🎯 **Interview Mode Active** - Predict each step before revealing!")
                
                current_idx = st.session_state.current_step_index
                
                if current_idx < len(simulation_steps):
                    current_step = simulation_steps[current_idx]
                    
                    # Show current state
                    st.markdown(f"### Step {current_step.get('step', current_idx + 1)}")
                    
                    # Display step details
                    step_container = st.container()
                    with step_container:
                        if 'low' in current_step and 'high' in current_step:
                            st.code(f"low={current_step['low']}, high={current_step['high']}, mid={current_step.get('mid', '?')}, value={current_step.get('value', '?')}")
                        elif 'array' in current_step:
                            st.code(f"Array: {current_step['array']}")
                    
                    # Generate prediction question
                    if not st.session_state.prediction_answered and current_idx < len(simulation_steps) - 1:
                        question = generate_prediction_question(current_step, algo_type)
                        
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
                    
                    # Next step button
                    if st.session_state.prediction_answered or current_idx == len(simulation_steps) - 1:
                        if st.button("➡️ Next Step"):
                            st.session_state.current_step_index += 1
                            st.session_state.prediction_answered = False
                            st.rerun()
                    
                    # Reset button
                    if st.button("🔄 Reset Simulation"):
                        st.session_state.current_step_index = 0
                        st.session_state.prediction_answered = False
                        st.rerun()
                
                else:
                    st.success("🎉 Simulation Complete!")
                    log_activity("simulation_completed", "All steps completed")
                    if st.button("🔄 Restart"):
                        st.session_state.current_step_index = 0
                        st.session_state.prediction_answered = False
                        st.rerun()
            
            else:
                # Normal mode - show all steps
                viz_col1, viz_col2 = st.columns([2, 1])
                
                with viz_col1:
                    # Timeline view
                    for step_data in simulation_steps[:10]:  # Limit to first 10 steps
                        step_num = step_data.get('step', 0)
                        
                        if 'low' in step_data and 'high' in step_data and 'mid' in step_data:
                            step_text = f"low={step_data['low']}, high={step_data['high']}, mid={step_data['mid']}, value={step_data['value']}"
                            render_timeline_step(step_num, step_text)
                        elif 'action' in step_data:
                            step_text = f"{step_data['action']}: {step_data.get('message', '')}"
                            render_timeline_step(step_num, step_text)
                
                with viz_col2:
                    # Visualization chart
                    viz_result = visualize_algorithm(code_input, array, target)
                    if viz_result:
                        st.pyplot(viz_result)
                
                log_activity("visualization_shown", "Timeline displayed")
        else:
            st.info("No simulation steps generated. Check your code.")
    else:
        st.info("Algorithm not detected yet. Keep typing!")
else:
    st.info("💡 Write algorithm code above to see step-by-step visualization")

# Save Progress Button
st.markdown("---")
col_save1, col_save2, col_save3 = st.columns([1, 1, 1])

with col_save2:
    if st.button("💾 Save Progress", type="primary", use_container_width=True):
        if code_input.strip() and algo_type:
            algo_name_map = {
                'binary_search': 'Binary Search',
                'bubble_sort': 'Bubble Sort',
                'bfs': 'Breadth First Search'
            }
            algo_name = algo_name_map.get(algo_type, algo_type)
            
            gaps = detect_gaps(code_input)
            has_gaps = len(gaps) > 0
            update_progress(algo_name, has_gaps, gaps)
            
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
st.caption("🎓 AlgoMentor AI - Professional Interactive Algorithm Learning Platform")
