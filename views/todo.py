import streamlit as st
import json
import os
from datetime import datetime

# --- FILE PATH ---
TODO_FILE = "data/todo/todos.json"

# --- HELPER FUNCTIONS ---

def load_todos():
    """Loads tasks from the JSON file."""
    if not os.path.exists(TODO_FILE):
        return []
    try:
        with open(TODO_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_todos(todos):
    """Saves tasks to the JSON file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=4)

def run_todo_app():
    """Main function to run the To-Do List page."""
    st.title("✅ To-Do List")
    st.write("Organize your tasks, set priorities, and keep track of deadlines.")

    todos = load_todos()

    # --- ADD NEW TASK ---
    with st.expander("➕ Add a New Task", expanded=False):
        with st.form("new_task_form", clear_on_submit=True):
            task = st.text_input("Task Description", placeholder="e.g., Finish Python project")
            due_date = st.date_input("Due Date", min_value=datetime.today())
            priority = st.selectbox("Priority", ["Low", "Medium", "High", "Urgent"])
            submitted = st.form_submit_button("Add Task")

            if submitted and task:
                new_todo = {
                    "task": task,
                    "due_date": due_date.strftime("%Y-%m-%d"),
                    "status": "pending",
                    "priority": priority,
                }
                todos.append(new_todo)
                save_todos(todos)
                st.success("Task added successfully!")
                st.rerun()

    # --- FILTER TASKS ---
    st.sidebar.header("Filter Tasks")
    filter_status = st.sidebar.selectbox("Filter by Status", ["All", "pending", "completed"])
    filter_priority = st.sidebar.selectbox("Filter by Priority", ["All", "Low", "Medium", "High", "Urgent"])

    # --- DISPLAY TASKS ---
    st.header("Your Tasks")

    if not todos:
        st.info("You have no tasks yet. Add one above!")
    else:
        filtered_todos = todos
        if filter_status != "All":
            filtered_todos = [t for t in filtered_todos if t["status"] == filter_status]
        if filter_priority != "All":
            filtered_todos = [t for t in filtered_todos if t["priority"] == filter_priority]

        if not filtered_todos:
            st.warning("No tasks match your current filters.")
        else:
            # --- MODIFIED SORTING ---
            # Sort by completion status first (pending tasks on top), then by due date
            filtered_todos.sort(key=lambda x: (x["status"] == "completed", x["due_date"]))

            priority_colors = {
                "Urgent": "#ff4b4b",  # red
                "High": "#ffac33",   # orange
                "Medium": "#268bd2", # blue
                "Low": "#fafafa"      # default/white
            }

            for i, todo in enumerate(filtered_todos):
                # Using the original index from the main `todos` list to create a more stable key
                try:
                    original_index = todos.index(todo)
                except ValueError:
                    # Fallback for safety, though it should not happen in this logic
                    original_index = i

                col1, col2, col3 = st.columns([0.05, 0.8, 0.15])

                with col1:
                    completed = st.checkbox("", key=f"check_{original_index}", value=todo["status"] == "completed")
                    if completed != (todo["status"] == "completed"):
                        todo["status"] = "completed" if completed else "pending"
                        save_todos(todos)
                        st.rerun()

                with col2:
                    # --- MODIFIED COLOR LOGIC ---
                    today = datetime.now().date()
                    due_date_obj = datetime.strptime(todo["due_date"], "%Y-%m-%d").date()
                    
                    text_style = ""
                    if todo["status"] == "completed":
                        text_style = "text-decoration: line-through; color: gray;"
                    elif due_date_obj < today:
                        text_style = "color: red; font-weight: bold;"  # Overdue is always red and bold
                    else:
                        # Color by priority for pending, non-overdue tasks
                        priority_color = priority_colors.get(todo['priority'], "#fafafa")
                        text_style = f"color: {priority_color};"

                    st.markdown(f"""
                        <div style="{text_style}">
                            <b>{todo['task']}</b><br>
                            <small>Due: {todo['due_date']} | Priority: <span style="font-weight:bold;">{todo['priority']}</span></small>
                        </div>
                    """, unsafe_allow_html=True)


                with col3:
                    if st.button("🗑️", key=f"del_{original_index}"):
                        todos.remove(todo)
                        save_todos(todos)
                        st.rerun()

