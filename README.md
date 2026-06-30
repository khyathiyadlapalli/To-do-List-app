## ✨ Features

* 💾 **Persistent File Storage:** Tasks automatically write and sync to a local text file (`todo.txt`), ensuring your objectives are safely retained between app restarts or browser closures.
* 🧠 **Reactive State Management:** Leverages Streamlit's `session_state` engine to accurately maintain app memory across dynamic web page refreshes.
* 🧼 **Batch Task Completion:** Seamlessly check off finished objectives and flush them out simultaneously with a dedicated "Clear Completed Tasks" action.
* 📊 **Live Metrics:** Includes a real-time analytics counter at the footer tracking your overall pending workload.
* 🎨 **Clean UI Separation:** Utilizes a sidebar container for incoming data entries, leaving the main content area focused purely on managing current tasks.

* ## 🛠️ Architecture & Core Concepts

Streamlit operates on a **reactive paradigm**—re-running the entire Python script from top to bottom on every user click or input. This application handles that execution flow through three decoupled layers:

### 1. Data Persistence (File I/O)
* **`load_tasks()`**: Reads data line-by-line from `todo.txt` on application startup, utilizing `UTF-8` encoding to fully support emojis and specialized characters.
* **`save_tasks()`**: Overwrites the flat-file backend database instantaneously whenever tasks are created, individual targets are removed, or the list is flushed.

### 2. State Retention
* Normal local Python variables reset to empty arrays on page re-runs. This app bypasses data loss by initializing a memory bridge via `st.session_state.tasks`, mapping active operations directly to the browser session.

### 3. Dynamic UI Grid
* Loops through the data tree to isolate tasks into an asymmetric responsive horizontal grid (`st.columns([0.85, 0.15])`). Every individual widget is assigned a mathematically unique ID mapping via `key=f"task_{index}"` to safely avoid internal element-naming collisions.
