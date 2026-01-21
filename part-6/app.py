"""
Part 6: Homework - Personal To-Do List App
==========================================
See Instruction.md for full requirements.

How to Run:
1. Make sure venv is activated
2. Run: python app.py
3. Open browser: http://localhost:5000
"""

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data - your tasks list
TASKS = [
    {'id': 1, 'title': 'Learn Flask', 'status': 'Completed', 'priority': 'High'},
    {'id': 2, 'title': 'Build To-Do App', 'status': 'In Progress', 'priority': 'Medium'},
    {'id': 3, 'title': 'Push to GitHub', 'status': 'Pending', 'priority': 'Low'},
]

# Counter for new task IDs
next_id = 4

# =============================================================================
# ROUTES
# =============================================================================

@app.route('/')
def index():
    """Display all tasks"""
    return render_template('index.html', tasks=TASKS)


@app.route('/task/<int:task_id>')
def task_detail(task_id):
    """View single task details"""
    task = None
    for t in TASKS:
        if t['id'] == task_id:
            task = t
            break
    return render_template('task.html', task=task, task_id=task_id)


@app.route('/add', methods=['GET', 'POST'])
def add_task():
    """Page with a form to add new task"""
    global next_id
    
    if request.method == 'POST':
        # Get form data
        title = request.form.get('title', '').strip()
        priority = request.form.get('priority', 'Medium')
        
        if title:  # Only add if title is not empty
            new_task = {
                'id': next_id,
                'title': title,
                'status': 'Pending',
                'priority': priority
            }
            TASKS.append(new_task)
            next_id += 1
            return redirect(url_for('index'))
    
    return render_template('add.html')


@app.route('/about')
def about():
    """About the app page"""
    return render_template('about.html', total_tasks=len(TASKS))


@app.route('/priority/<priority_level>')
def filter_by_priority(priority_level):
    """Filter tasks by priority"""
    filtered_tasks = [t for t in TASKS if t['priority'] == priority_level]
    return render_template('index.html', tasks=filtered_tasks, priority_filter=priority_level)


if __name__ == '__main__':
    app.run(debug=True)
