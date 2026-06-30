import streamlit as st
import os

# File where tasks will be saved
TODO_FILE = "todo.txt"

def load_tasks():
    """Loads tasks from the file."""
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as file:
        return [line.strip() for line in file.readlines() if line.strip()]

def save_tasks(tasks):
    """Saves the current tasks back to the file."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(f"{task}\n")

# --- Streamlit UI Setup ---
st.set_page_config(page_title="Productivity To-Do App", page_icon="📝", layout="centered")

st.title("📝 Modern To-Do Web App")
st.write("Keep track of your daily goals and stay productive!")

# Initialize session state for tasks so it doesn't reset on every click
if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

# --- Sidebar: Add New Task ---
st.sidebar.header("Add a New Task")
new_task = st.sidebar.text_input("What do you need to do?", placeholder="e.g., Buy groceries...")
if st.sidebar.button("➕ Add Task", use_container_width=True):
    if new_task.strip():
        st.session_state.tasks.append(new_task.strip())
        save_tasks(st.session_state.tasks)
        st.sidebar.success(f"Added: '{new_task}'")
        st.rerun()  # Refresh the page to show the new task
    else:
        st.sidebar.error("Task cannot be empty!")

# --- Main App Layout: View & Manage Tasks ---
st.subheader("Your Tasks")

if not st.session_state.tasks:
    st.info("Your to-do list is empty. Add some tasks using the sidebar!")
else:
    # We will track which tasks need to be deleted
    tasks_to_keep = []
    
    for index, task in enumerate(st.session_state.tasks):
        # Create a clean horizontal layout for each task
        col1, col2 = st.columns([0.85, 0.15])
        
        with col1:
            # We use checkboxes. If checked, the user wants to mark it complete (delete it)
            is_checked = st.checkbox(task, key=f"task_{index}")
            if not is_checked:
                tasks_to_keep.append(task)
                
        with col2:
            # An explicit delete button for convenience
            if st.button("🗑️", key=f"del_{index}"):
                st.session_state.tasks.pop(index)
                save_tasks(st.session_state.tasks)
                st.rerun()

    # If any checkboxes were ticked, add a button to clear completed tasks
    if len(tasks_to_keep) < len(st.session_state.tasks):
        if st.button("🧼 Clear Completed Tasks", type="primary"):
            st.session_state.tasks = tasks_to_keep
            save_tasks(st.session_state.tasks)
            st.rerun()

# --- Footer Statistics ---
st.markdown("---")
total_tasks = len(st.session_state.tasks)
st.metric(label="Total Pending Tasks", value=total_tasks)