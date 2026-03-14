"""
UI Layout Module
Professional UI components and styling for AlgoMentor AI
"""

import streamlit as st

def apply_custom_css():
    """Apply custom CSS for professional styling."""
    st.markdown("""
    <style>
        /* Main header styling */
        .main-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        .main-header h1 {
            color: white;
            margin: 0;
            font-size: 2.5rem;
            font-weight: 700;
        }
        
        .main-header p {
            color: rgba(255, 255, 255, 0.9);
            margin: 0.5rem 0 0 0;
            font-size: 1.1rem;
        }
        
        /* Card styling */
        .analysis-card {
            background: white;
            padding: 1.5rem;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            margin-bottom: 1rem;
            border-left: 4px solid #667eea;
        }
        
        .success-card {
            border-left-color: #10b981;
        }
        
        .warning-card {
            border-left-color: #f59e0b;
        }
        
        .error-card {
            border-left-color: #ef4444;
        }
        
        /* Timeline styling */
        .timeline-step {
            background: #f8fafc;
            padding: 1rem;
            border-radius: 6px;
            margin-bottom: 0.5rem;
            border-left: 3px solid #667eea;
        }
        
        .timeline-step:hover {
            background: #f1f5f9;
            transform: translateX(2px);
            transition: all 0.2s;
        }
        
        /* Badge styling */
        .badge {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 12px;
            font-size: 0.875rem;
            font-weight: 600;
        }
        
        .badge-success {
            background: #d1fae5;
            color: #065f46;
        }
        
        .badge-warning {
            background: #fef3c7;
            color: #92400e;
        }
        
        .badge-error {
            background: #fee2e2;
            color: #991b1b;
        }
        
        .badge-info {
            background: #dbeafe;
            color: #1e40af;
        }
        
        /* Activity feed styling */
        .activity-item {
            padding: 0.75rem;
            border-bottom: 1px solid #e5e7eb;
            font-size: 0.9rem;
        }
        
        .activity-item:last-child {
            border-bottom: none;
        }
        
        /* Complexity metrics */
        .complexity-metric {
            text-align: center;
            padding: 1rem;
            background: #f8fafc;
            border-radius: 6px;
            margin: 0.5rem 0;
        }
        
        .complexity-value {
            font-size: 1.5rem;
            font-weight: 700;
            color: #667eea;
        }
        
        .complexity-label {
            font-size: 0.875rem;
            color: #64748b;
            margin-top: 0.25rem;
        }
        
        /* Code editor enhancements */
        .stTextArea textarea {
            font-family: 'Monaco', 'Menlo', 'Ubuntu Mono', monospace;
            font-size: 14px;
            line-height: 1.6;
        }
        
        /* Focus indicators */
        textarea:focus, input:focus {
            outline: 2px solid #667eea !important;
            outline-offset: 2px;
        }
        
        /* Panel headers */
        .panel-header {
            font-size: 1.25rem;
            font-weight: 600;
            color: #1e293b;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #e5e7eb;
        }
        
        /* Prediction quiz styling */
        .prediction-quiz {
            background: #fef3c7;
            padding: 1.5rem;
            border-radius: 8px;
            border: 2px solid #fbbf24;
            margin: 1rem 0;
        }
        
        /* Array visualization */
        .array-viz {
            font-family: monospace;
            font-size: 1.1rem;
            padding: 1rem;
            background: #1e293b;
            color: #e2e8f0;
            border-radius: 6px;
            overflow-x: auto;
        }
    </style>
    """, unsafe_allow_html=True)

def render_header():
    """Render the main application header."""
    st.markdown("""
    <div class="main-header">
        <h1>🎓 AlgoMentor AI</h1>
        <p>Real-Time Interactive Algorithm Learning Platform</p>
    </div>
    """, unsafe_allow_html=True)

def render_algorithm_badge(algorithm_name):
    """Render algorithm detection badge."""
    st.markdown(f"""
    <div style="text-align: center; margin: 1rem 0;">
        <span class="badge badge-success" style="font-size: 1rem; padding: 0.5rem 1.5rem;">
            🔍 {algorithm_name} Detected
        </span>
    </div>
    """, unsafe_allow_html=True)

def render_complexity_card(complexity_info):
    """Render complexity analysis card."""
    if not complexity_info:
        return
    
    st.markdown(f"""
    <div class="analysis-card">
        <h3 style="margin-top: 0; color: #1e293b;">⚡ Complexity Analysis</h3>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem;">
            <div class="complexity-metric">
                <div class="complexity-value">{complexity_info['time_complexity']}</div>
                <div class="complexity-label">Time Complexity</div>
            </div>
            <div class="complexity-metric">
                <div class="complexity-value">{complexity_info['space_complexity']}</div>
                <div class="complexity-label">Space Complexity</div>
            </div>
        </div>
        <div style="margin-top: 1rem; text-align: center;">
            <span class="badge badge-{complexity_info['color']}" style="font-size: 1rem;">
                {complexity_info['emoji']} {complexity_info['rating']}
            </span>
        </div>
        <p style="margin-top: 1rem; color: #64748b; font-size: 0.9rem;">
            {complexity_info['description']}
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_gap_alert(gap):
    """Render concept gap alert."""
    st.markdown(f"""
    <div class="analysis-card error-card">
        <h4 style="margin-top: 0; color: #dc2626;">⚠️ {gap['concept']}</h4>
        <p style="margin: 0.5rem 0; font-weight: 600; color: #991b1b;">
            Issue: {gap['issue']}
        </p>
        <p style="margin: 0; color: #64748b; font-size: 0.9rem;">
            {gap['explanation']}
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_timeline_step(step_num, step_data):
    """Render a single timeline step."""
    st.markdown(f"""
    <div class="timeline-step">
        <strong style="color: #667eea;">Step {step_num}</strong>
        <div style="margin-top: 0.5rem; font-family: monospace; font-size: 0.9rem;">
            {step_data}
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_activity_feed(activities):
    """Render activity feed."""
    if not activities:
        st.info("No activities yet. Start coding to see your learning journey!")
        return
    
    st.markdown('<div class="panel-header">📊 Recent Activity</div>', unsafe_allow_html=True)
    
    for activity in reversed(activities):
        timestamp = activity["timestamp"].strftime("%H:%M:%S")
        icon = activity["icon"]
        details = activity["details"]
        
        st.markdown(f"""
        <div class="activity-item">
            {icon} <strong>{details}</strong> <span style="color: #94a3b8;">• {timestamp}</span>
        </div>
        """, unsafe_allow_html=True)

def render_prediction_quiz(question):
    """Render prediction quiz interface."""
    st.markdown(f"""
    <div class="prediction-quiz">
        <h4 style="margin-top: 0; color: #92400e;">🤔 Prediction Challenge</h4>
        <p style="margin-bottom: 1rem; color: #78350f;">{question['text']}</p>
    </div>
    """, unsafe_allow_html=True)
