# AlgoMentor AI

An AI-assisted learning tool with **Real-Time Live Analysis** that automatically detects algorithms, identifies conceptual mistakes, visualizes execution, provides learning recommendations, and tracks progress - all while you type!

## Features

### 🆕 NEW: Live Analysis While Typing
- **Real-Time Algorithm Detection**: Automatically identifies which algorithm you're writing
- **Instant Concept Gap Detection**: Highlights mistakes as you type
- **Automatic Visualization**: Shows step-by-step execution without clicking buttons
- **Live AI Explanations**: Immediate feedback on detected issues
- **Dynamic Recommendations**: Updates suggestions in real-time
- **Zero-Click Analysis**: Just type and see results instantly!

### Core Features
- **Code Analysis**: Detects common mistakes in Binary Search, Bubble Sort, and BFS
- **Algorithm Simulation**: Step-by-step execution with internal state tracking
- **Algorithm Visualization**: Visual representations of algorithm execution
- **AI Explanations**: Beginner-friendly explanations of detected issues
- **Learning Recommendations**: Personalized practice problems and resources

### Learning Path Tracker
- **Progress Tracking**: Automatically tracks which algorithms you've mastered
- **Learning History**: Maintains a complete history of your learning sessions
- **Personalized Path**: Generates customized learning paths based on your progress
- **Smart Recommendations**: Suggests what to practice next based on your gaps
- **Statistics Dashboard**: View completion rates and learning metrics

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Or:

```bash
python -m streamlit run app.py
```

The app will open at http://localhost:8501

## Supported Algorithms

- Binary Search
- Bubble Sort
- Breadth First Search (BFS)

## How It Works

### Live Analysis Pipeline

```
Start Typing Code
    ↓
Automatic Rerun (Streamlit detects change)
    ↓
Algorithm Detector (identifies algorithm type)
    ↓
Display: "🔍 Detected Algorithm: Binary Search"
    ↓
Concept Gap Detection (checks for mistakes)
    ↓
Display: Gaps + AI Explanations (real-time)
    ↓
Algorithm Simulation Engine (runs simulation)
    ↓
Display: Step-by-step visualization (automatic)
    ↓
Visualization Engine (creates charts)
    ↓
Display: Visual representations
    ↓
Learning Recommendation (suggests next steps)
    ↓
Display: Topics and practice problems
    ↓
[User clicks "Save Progress"]
    ↓
Learning Path Tracker (updates progress)
```

### Key Difference: No "Analyze" Button!
Just start typing and watch the magic happen in real-time.

### Learning Path Tracker

The tracker automatically:
1. **Detects** which algorithm you're working on
2. **Analyzes** if you have concept gaps
3. **Updates** your progress:
   - ✅ **Completed**: No gaps detected
   - 🔄 **Needs Practice**: Gaps found, needs review
4. **Recommends** what to learn next
5. **Tracks** your overall completion rate

Progress is stored in `student_progress.json`:

```json
{
  "student_progress": {
    "Binary Search": "completed",
    "Bubble Sort": "needs_practice",
    "Breadth First Search": "needs_practice"
  },
  "history": [
    {
      "algorithm": "Binary Search",
      "status": "completed",
      "timestamp": "2026-03-12T22:20:06",
      "gaps_detected": 0
    }
  ],
  "last_updated": "2026-03-12T22:20:06"
}
```

## Project Structure

```
├── app.py                      # Main Streamlit application
├── gap_detector.py             # Concept gap detection engine
├── algorithm_simulator.py      # Algorithm simulation engine (NEW)
├── visualizer.py               # Visualization engine
├── ai_explainer.py             # AI explanation layer
├── recommendation.py           # Learning recommendations
├── learning_tracker.py         # Learning path tracker (NEW)
├── test_learning_tracker.py    # Test script for tracker
├── requirements.txt            # Python dependencies
├── student_progress.json       # Progress data (auto-generated)
└── README.md                   # Documentation
```

## Example Usage

### Live Analysis Experience

1. **Open the app** at http://localhost:8501
2. **Start typing** your algorithm code in the editor
3. **Watch in real-time** as the system:
   - Detects which algorithm you're writing
   - Highlights any concept gaps
   - Shows step-by-step simulation
   - Provides AI explanations
   - Suggests learning resources
4. **Fix any issues** and see instant feedback
5. **Click "Save Progress"** when you're done

### Example: Typing Binary Search

**You type:**
```python
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low < high:  # Bug here!
```

**System shows instantly:**
- 🔍 Detected Algorithm: Binary Search
- 🔴 Concept Gap: Incorrect boundary condition
- 🤖 Explanation: "Your loop may skip the final element..."
- 🔄 Simulation showing the issue
- 📚 Recommendation: Practice boundary cases

**You fix it:**
```python
    while low <= high:  # Fixed!
```

**System responds:**
- ✅ No concept gaps detected!
- 🎈 [Balloons animation]
- 🎉 Ready to save as "Completed"

## Testing the Learning Tracker

Run the test script to see the tracker in action:

```bash
python test_learning_tracker.py
```

This will simulate a student's learning journey and display:
- Progress updates
- Learning statistics
- Personalized learning path
- Next recommendations

## Learning Path Features

### In the Sidebar
- **Completion metrics**: See how many algorithms you've mastered
- **Learning path**: View completed, needs practice, and recommended algorithms
- **Next recommendation**: Get smart suggestions on what to practice next

### After Analysis
- **Progress update**: See your status change in real-time
- **Completion rate**: Track your overall progress percentage
- **Recent activity**: Review your learning history

## Future Enhancements

- Support for more algorithms (DFS, Quick Sort, Merge Sort, etc.)
- Spaced repetition recommendations
- Difficulty progression tracking
- Collaborative learning features
- Export progress reports

## License

MIT License
