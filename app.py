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

st.set_page_config(page_title="AlgoMentor AI - Live Analysis", layout="wide")

# Custom CSS and JavaScript for better accessibility and autocomplete handling
st.markdown("""
<style>
    /* Improve accessibility with better focus indicators */
    textarea:focus, input:focus {
        outline: 2px solid #4CAF50 !important;
        outline-offset: 2px;
    }
    
    /* Better visual hierarchy */
    .stTextInput > label {
        font-weight: 600;
        color: #1f1f1f;
    }
    
    /* Improve code editor visibility */
    .stTextArea > label {
        font-weight: 600;
        font-size: 1.1rem;
    }
</style>

<script>
    // Fix autocomplete attributes and ensure proper label associations
    document.addEventListener('DOMContentLoaded', function() {
        fixAccessibility();
    });
    
    // Run on Streamlit reruns
    window.addEventListener('load', function() {
        setTimeout(fixAccessibility, 100);
    });
    
    function fixAccessibility() {
        // Set autocomplete attribute on all text inputs
        const textInputs = document.querySelectorAll('input[type="text"]');
        textInputs.forEach(function(input) {
            input.setAttribute('autocomplete', 'off');
        });
        
        // Set autocomplete on textareas
        const textareas = document.querySelectorAll('textarea');
        textareas.forEach(function(textarea) {
            textarea.setAttribute('autocomplete', 'off');
        });
        
        // Ensure labels are properly associated with inputs
        const stTextInputs = document.querySelectorAll('.stTextInput');
        stTextInputs.forEach(function(container) {
            const label = container.querySelector('label');
            const input = container.querySelector('input');
            if (label && input && !input.id) {
                const id = 'input-' + Math.random().toString(36).substr(2, 9);
                input.id = id;
                label.setAttribute('for', id);
            }
        });
        
        // Ensure textareas have proper label associations
        const stTextAreas = document.querySelectorAll('.stTextArea');
        stTextAreas.forEach(function(container) {
            const label = container.querySelector('label');
            const textarea = container.querySelector('textarea');
            if (label && textarea && !textarea.id) {
                const id = 'textarea-' + Math.random().toString(36).substr(2, 9);
                textarea.id = id;
                label.setAttribute('for', id);
            }
        });
    }
    
    // Re-run on Streamlit updates
    const observer = new MutationObserver(function(mutations) {
        fixAccessibility();
    });
    
    observer.observe(document.body, {
        childList: true,
        subtree: true
    });
</script>
""", unsafe_allow_html=True)

st.title("🎓 AlgoMentor AI")
st.subheader("Real-Time AI-Assisted Algorithm Learning")

# Display Learning Progress in sidebar
with st.sidebar:
    st.header("📊 Your Learning Progress")
    
    # Get statistics
    stats = get_learning_statistics()
    
    # Display metrics
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Completed", stats["algorithms_completed"])
    with col2:
        st.metric("Need Practice", stats["algorithms_need_practice"])
    
    st.metric("Completion Rate", f"{stats['completion_rate']}%")
    
    # Learning Path
    st.markdown("---")
    st.subheader("🎯 Learning Path")
    
    learning_path = generate_learning_path()
    
    if learning_path["completed"]:
        st.markdown("**Completed ✓**")
        for algo in learning_path["completed"]:
            st.markdown(f"✅ {algo}")
    
    if learning_path["needs_practice"]:
        st.markdown("**Needs Practice**")
        for algo in learning_path["needs_practice"]:
            st.markdown(f"🔄 {algo}")
    
    if learning_path["recommended"]:
        st.markdown("**Recommended Next**")
        for algo in learning_path["recommended"]:
            st.markdown(f"📌 {algo}")
    
    # Next recommendation
    st.markdown("---")
    next_rec = get_next_recommendation()
    if next_rec["priority"] == "high":
        st.warning(f"**Next:** {next_rec['algorithm']}")
    elif next_rec["priority"] == "medium":
        st.info(f"**Next:** {next_rec['algorithm']}")
    else:
        st.success(f"**Next:** {next_rec['algorithm']}")
    st.caption(next_rec["reason"])
    
    st.markdown("---")
    st.header("Input Parameters")
    
    # Add hidden HTML for better accessibility
    st.markdown("""
        <div role="region" aria-label="Algorithm Input Parameters">
        <p class="sr-only">Enter test data for algorithm simulation</p>
        </div>
    """, unsafe_allow_html=True)
    
    array_input = st.text_input(
        "Array (comma-separated)", 
        "1,3,5,7,9,11,13", 
        key="array_input",
        help="Enter numbers separated by commas, e.g., 1,3,5,7,9",
        label_visibility="visible"
    )
    target_input = st.text_input(
        "Target Value", 
        "7", 
        key="target_input",
        help="Enter the number to search for in the array",
        label_visibility="visible"
    )
    
    st.info("💡 **Live Analysis Mode**\nType your code and see real-time feedback!")
    st.caption("Supported: Binary Search, Bubble Sort, BFS")

# Main code editor with live analysis
st.header("📝 Code Editor")
st.caption("✨ Start typing to see live analysis and visualization")

code_input = st.text_area(
    "Write your Python algorithm code here:",
    height=300,
    placeholder="def binary_search(arr, target):\n    low = 0\n    high = len(arr) - 1\n    \n    while low <= high:\n        mid = low + (high - low) // 2\n        \n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    \n    return -1",
    key="code_editor",
    help="Type or paste your algorithm code here. Analysis happens automatically as you type."
)

# Live Analysis - Triggers automatically when code changes
if code_input.strip():
    # Parse array and target
    try:
        array = [int(x.strip()) for x in array_input.split(",")]
        target = int(target_input)
    except:
        array = [1, 3, 5, 7, 9, 11, 13]
        target = 7
    
    # LIVE ALGORITHM DETECTION (works with minimal code)
    algo_type = detect_algorithm_type(code_input)
    
    if algo_type:
        algo_name_map = {
            'binary_search': 'Binary Search',
            'bubble_sort': 'Bubble Sort',
            'bfs': 'Breadth First Search'
        }
        detected_algo = algo_name_map.get(algo_type, 'Unknown Algorithm')
        
        # Display detected algorithm prominently
        st.success(f"🔍 **Detected Algorithm:** {detected_algo}")
    else:
        # Show helpful message for unrecognized code
        if len(code_input.strip()) > 20:
            st.info("💭 Algorithm not recognized yet. Keep typing or try: Binary Search, Bubble Sort, or BFS")
        else:
            st.info("💭 Keep typing... Algorithm detection in progress")
    
    # Proceed with full analysis if we have enough code (reduced threshold for better UX)
    if len(code_input.strip()) > 30:  # Lower threshold for faster feedback
        
        # LIVE CONCEPT GAP DETECTION
        gaps = detect_gaps(code_input)
        
        # Create two-column layout for live feedback
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("⚠️ Concept Gap Detection")
            if gaps:
                for gap in gaps:
                    with st.expander(f"🔴 {gap['concept']} - {gap['issue']}", expanded=True):
                        st.error(f"**Issue:** {gap['issue']}")
                        st.write(f"**Explanation:** {gap['explanation']}")
            else:
                st.success("✅ No concept gaps detected!")
                st.balloons()
        
        with col2:
            st.subheader("🤖 AI Explanation")
            if gaps:
                explanation = generate_explanation(gaps[0])
                st.info(explanation)
            else:
                st.success("🎉 Your code looks great! Keep up the good work.")
        
        # AUTOMATIC VISUALIZATION
        if algo_type:
            st.markdown("---")
            st.header("🔄 Live Algorithm Simulation")
            
            simulation_steps = simulate_algorithm(code_input, array, target)
            
            if simulation_steps:
                # Show step count
                total_steps = len(simulation_steps)
                st.info(f"📝 Simulating {detected_algo} with {total_steps} steps")
                
                # Add step navigation
                if total_steps > 10:
                    show_all = st.checkbox("Show all steps", value=False)
                    if not show_all:
                        max_steps = st.slider("Number of steps to display", 1, min(total_steps, 20), 5)
                        simulation_steps = simulation_steps[:max_steps]
                
                # Display step-by-step timeline
                for step_data in simulation_steps:
                    step_num = step_data.get('step', 0)
                    action = step_data.get('action', '')
                    
                    with st.container():
                        # Binary Search steps
                        if 'low' in step_data and 'high' in step_data and 'mid' in step_data:
                            st.markdown(f"**Step {step_num}:** `low = {step_data['low']}` | `high = {step_data['high']}` | `mid = {step_data['mid']}` | `value = {step_data['value']}`")
                            st.code(step_data.get('comparison', ''), language='text')
                            
                            # Visual array representation
                            arr = step_data['array']
                            low, mid, high = step_data['low'], step_data['mid'], step_data['high']
                            array_display = "Array: ["
                            for i, val in enumerate(arr):
                                if i == mid:
                                    array_display += f"**{val}**"
                                elif low <= i <= high:
                                    array_display += f"{val}"
                                else:
                                    array_display += f"~~{val}~~"
                                if i < len(arr) - 1:
                                    array_display += ", "
                            array_display += "]"
                            st.markdown(array_display)
                            st.markdown(f"{'&nbsp;' * (8 + sum(len(str(arr[j])) + 2 for j in range(mid)))}↑ mid")
                        
                        # Action steps (move left/right, found, not found)
                        elif action in ['move right', 'move left', 'FOUND', 'NOT FOUND']:
                            if action == 'FOUND':
                                st.success(f"**Step {step_num}:** ✅ {step_data.get('result', 'Target found!')}")
                            elif action == 'NOT FOUND':
                                st.error(f"**Step {step_num}:** ❌ {step_data.get('result', 'Target not found')}")
                            else:
                                st.markdown(f"**Step {step_num}:** → {step_data.get('reason', action)}")
                        
                        # Bubble Sort steps
                        elif action in ['START', 'PASS START', 'PASS END', 'COMPARE', 'SWAP', 'EARLY EXIT', 'COMPLETE']:
                            if action == 'START':
                                st.markdown(f"**Step {step_num}:** 🚀 {step_data.get('message', 'Starting sort')}")
                            elif action == 'PASS START':
                                st.markdown(f"**Step {step_num}:** 🔄 {step_data.get('message', 'Pass started')}")
                            elif action == 'COMPARE':
                                st.markdown(f"**Step {step_num}:** 🔍 Comparing `arr[{step_data['index1']}] = {step_data['value1']}` vs `arr[{step_data['index2']}] = {step_data['value2']}`")
                                
                                # Visual array with highlighted indices
                                arr = step_data['array']
                                idx1, idx2 = step_data['index1'], step_data['index2']
                                array_display = "Array: ["
                                for i, val in enumerate(arr):
                                    if i == idx1 or i == idx2:
                                        array_display += f"**{val}**"
                                    else:
                                        array_display += f"{val}"
                                    if i < len(arr) - 1:
                                        array_display += ", "
                                array_display += "]"
                                st.markdown(array_display)
                            elif action == 'SWAP':
                                st.warning(f"**Step {step_num}:** 🔄 {step_data.get('message', 'Swapped elements')}")
                                st.code(f"Array after swap: {step_data['array']}", language='text')
                            elif action == 'PASS END':
                                swapped = step_data.get('swapped', False)
                                if swapped:
                                    st.markdown(f"**Step {step_num}:** ✓ {step_data.get('message', 'Pass complete')}")
                                else:
                                    st.info(f"**Step {step_num}:** ℹ️ {step_data.get('message', 'No swaps')}")
                            elif action == 'EARLY EXIT':
                                st.success(f"**Step {step_num}:** ⚡ {step_data.get('message', 'Early exit')}")
                            elif action == 'COMPLETE':
                                st.success(f"**Step {step_num}:** ✅ {step_data.get('message', 'Complete')}")
                        
                        # BFS steps
                        elif action in ['DEQUEUE', 'ENQUEUE', 'SKIP']:
                            st.markdown(f"**Step {step_num}:** {step_data.get('message', action)}")
                            col_q, col_v = st.columns(2)
                            with col_q:
                                st.code(f"Queue: {step_data.get('queue', [])}", language='text')
                            with col_v:
                                st.code(f"Visited: {step_data.get('visited', [])}", language='text')
                        
                        st.markdown("---")
                
                # Mistake Overlay - Connect gaps with simulation insights
                if gaps:
                    st.header("⚠️ Mistake Overlay")
                    for gap in gaps:
                        with st.expander(f"🔗 Detected Issue: {gap['issue']}", expanded=True):
                            st.error(f"**Code Pattern:** {gap['concept']}")
                            st.warning(f"**Simulation Insight:** {gap['explanation']}")
                            
                            # Provide specific impact based on gap type
                            if 'boundary condition' in gap['issue'].lower():
                                st.info("**Impact:** The simulation shows how the loop terminates. "
                                       "With `while low < high`, the final element at index `low` is never checked.")
                            elif 'optimization' in gap['issue'].lower():
                                st.info("**Impact:** The simulation reveals unnecessary comparisons. "
                                       "An optimized version would exit early when no swaps occur.")
                            elif 'visited' in gap['issue'].lower():
                                st.info("**Impact:** Without a visited set, the simulation would revisit nodes, "
                                       "causing infinite loops in graphs with cycles.")
            
            # Visualization
            st.markdown("---")
            st.header("📊 Algorithm Visualization")
            viz_result = visualize_algorithm(code_input, array, target)
            if viz_result:
                st.pyplot(viz_result)
        
        # LEARNING RECOMMENDATIONS
        if gaps:
            st.markdown("---")
            st.header("📚 Learning Recommendations")
            recommendations = get_recommendations(gaps[0])
            
            col_rec1, col_rec2 = st.columns(2)
            with col_rec1:
                st.info(f"**📖 Topic to Review:**\n{recommendations['topic']}")
                st.info(f"**💡 Practice Problem:**\n{recommendations['problem']}")
            with col_rec2:
                st.info(f"**🔗 Resource:**\n{recommendations['resource']}")
        
        # LEARNING TRACKER UPDATE
        # Add a button to save progress (to avoid updating on every keystroke)
        st.markdown("---")
        if st.button("💾 Save Progress", type="primary"):
            if algo_type:
                algo_name = algo_name_map.get(algo_type, algo_type)
                has_gaps = len(gaps) > 0
                update_progress(algo_name, has_gaps, gaps)
                
                st.header("📈 Progress Updated")
                if has_gaps:
                    st.warning(f"✏️ {algo_name} marked as 'Needs Practice' - Keep working on it!")
                else:
                    st.success(f"🎉 {algo_name} marked as 'Completed' - Great job!")
                
                updated_path = generate_learning_path()
                st.info(f"📊 Progress: {updated_path['total_attempted']} algorithms attempted | "
                       f"{updated_path['completion_rate']}% completion rate")
                
                # Trigger sidebar refresh
                st.rerun()

else:
    # Show helpful message when editor is empty
    st.info("👋 Welcome! Start typing your algorithm code above to see live analysis and feedback.")
    st.markdown("""
    **Try these algorithms:**
    - Binary Search
    - Bubble Sort  
    - Breadth First Search (BFS)
    
    **Features:**
    - 🔍 Real-time algorithm detection
    - ⚠️ Live concept gap detection
    - 🔄 Step-by-step simulation
    - 📊 Visual representations
    - 🤖 AI-powered explanations
    - 📚 Personalized recommendations
    """)

# Footer
st.markdown("---")

# Recent Activity Section
with st.expander("📜 Recent Learning Activity", expanded=False):
    recent = get_recent_activity(limit=10)
    if recent:
        for activity in reversed(recent):  # Show most recent first
            timestamp = activity.get('timestamp', 'Unknown')
            algo = activity.get('algorithm', 'Unknown')
            status = activity.get('status', 'Unknown')
            gaps = activity.get('gaps_detected', 0)
            
            # Format timestamp
            try:
                from datetime import datetime
                dt = datetime.fromisoformat(timestamp)
                time_str = dt.strftime("%Y-%m-%d %H:%M")
            except:
                time_str = timestamp
            
            # Display activity
            if status == "completed":
                st.markdown(f"✅ **{algo}** - Completed | {time_str}")
            else:
                st.markdown(f"🔄 **{algo}** - Needs Practice ({gaps} gaps) | {time_str}")
    else:
        st.info("No learning activity yet. Start analyzing some code!")

st.caption("AlgoMentor AI - Real-Time Interactive Algorithm Learning")
