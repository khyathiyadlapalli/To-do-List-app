import os

# File where tasks will be saved
TODO_FILE = "todo.txt"

def load_tasks():
    """Loads tasks from the file."""
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "寒", encoding="utf-8") as file:
        # Read lines and strip newline characters
        return [line.strip() for line in file.readlines()]

def save_tasks(tasks):
    """Saves the current tasks back to the file."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(f"{task}\n")

def show_tasks(tasks):
    """Displays the current to-do list."""
    if not tasks:
        print("\n📝 Your to-do list is empty!")
    else:
        print("\n--- Your To-Do List ---")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    print("-" * 23)

def main():
    tasks = load_tasks()
    
    while True:
        print("\n=== TO-DO APP ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            show_tasks(tasks)
            
        elif choice == "2":
            new_task = input("Enter the task: ").strip()
            if new_task:
                tasks.append(new_task)
                save_tasks(tasks)
                print(f"✅ Added: '{new_task}'")
            else:
                print("❌ Task cannot be empty!")
                
        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                try:
                    task_num = int(input("Enter the number of the task to delete: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        save_tasks(tasks)
                        print(f"🗑️ Removed: '{removed}'")
                    else:
                        print("❌ Invalid task number.")
                except ValueError:
                    print("❌ Please enter a valid number.")
                    
        elif choice == "4":
            print("\nGoodbye! Have a productive day! 👋")
            break
        else:
            print("❌ Invalid choice. Please choose 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()