# AlgoMentor AI - Quick Start Guide

## 🚀 Getting Started in 3 Steps

### 1. Start the App
```bash
python -m streamlit run app.py
```
Open http://localhost:8501 in your browser

### 2. Start Typing
Just begin writing your algorithm code in the editor. No need to click any buttons!

### 3. Watch the Magic
- Algorithm detected automatically
- Concept gaps highlighted in real-time
- Step-by-step visualization appears
- AI explanations shown instantly

## 💡 Live Analysis Features

### What Happens As You Type

**Empty Editor**
- Shows welcome message and instructions

**First Few Characters**
- "Keep typing... Algorithm detection in progress"

**After ~50 Characters**
- Algorithm detected and displayed
- Concept gap analysis begins
- Visualizations appear automatically

**When Code is Complete**
- Full analysis with all features
- Click "Save Progress" to update your learning path

## 🎯 Try These Examples

### Binary Search (Correct)
```python
def binary_search(arr, target):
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
    
    return -1
```

### Binary Search (With Bug)
```python
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low < high:  # ❌ Bug: should be <=
        mid = (low + high) // 2  # ❌ Potential overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1
```

**What You'll See:**
- 🔴 Boundary condition issue detected
- 🔴 Potential overflow issue detected
- 🤖 AI explains why these are problems
- 🔄 Simulation shows the bug in action

### Bubble Sort (Optimized)
```python
def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        swapped = False
        
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        if not swapped:
            break
    
    return arr
```

**Array Input:** 5,2,8,1,9

## 📊 Understanding the Interface

### Sidebar (Left)
- **Progress Metrics**: Completed vs Need Practice
- **Learning Path**: Your algorithm journey
- **Next Recommendation**: What to practice next
- **Input Parameters**: Array and target values

### Main Area (Right)
- **Code Editor**: Type your code here
- **Detected Algorithm**: Shows what you're writing
- **Concept Gaps**: Issues found in your code
- **AI Explanation**: Why issues matter and how to fix
- **Live Simulation**: Step-by-step execution
- **Visualization**: Charts and graphs
- **Recommendations**: What to learn next
- **Save Progress**: Button to update your learning path

## 🎓 Learning Tips

### Best Practices
1. **Start Simple**: Begin with basic algorithms
2. **Read Feedback**: Pay attention to AI explanations
3. **Fix Issues**: Correct bugs as they're detected
4. **Save Progress**: Click save when you're satisfied
5. **Review History**: Check recent activity to track improvement

### Common Patterns

**Binary Search Issues:**
- Boundary conditions (`<` vs `<=`)
- Mid calculation (overflow risk)
- Return value handling

**Bubble Sort Issues:**
- Missing optimization flag
- Inefficient loop ranges
- Unnecessary comparisons

**BFS Issues:**
- Missing visited set
- Wrong data structure (list vs deque)
- Infinite loops in cyclic graphs

## 🔧 Troubleshooting

**Q: Algorithm not detected?**
A: Make sure you have enough code (>50 chars) with key patterns

**Q: Analysis not updating?**
A: Streamlit auto-reruns on changes - just keep typing

**Q: Progress not saved?**
A: Click the "Save Progress" button explicitly

**Q: Too many steps in simulation?**
A: Use the slider to control how many steps to display

## 📈 Tracking Your Progress

### Completion Statuses
- ✅ **Completed**: No concept gaps detected
- 🔄 **Needs Practice**: Gaps found, needs review
- 📌 **Recommended**: Next in your learning path

### Progress Metrics
- **Completion Rate**: Percentage of algorithms mastered
- **Total Attempted**: Number of algorithms you've tried
- **Recent Activity**: Your learning history

## 🎯 Learning Path

The system recommends algorithms in this order:
1. Binary Search
2. Bubble Sort
3. Breadth First Search
4. Depth First Search
5. Quick Sort
6. Merge Sort
7. Dijkstra's Algorithm
8. Dynamic Programming

## 🌟 Pro Tips

1. **Live Feedback**: Don't wait to finish - watch feedback as you type
2. **Fix Incrementally**: Address one issue at a time
3. **Learn from Simulation**: Watch how your code executes step-by-step
4. **Use Recommendations**: Follow suggested practice problems
5. **Track Progress**: Save regularly to see your improvement

## 🚀 Ready to Learn?

Open the app and start typing your first algorithm!

```bash
python -m streamlit run app.py
```

Happy coding! 🎉
