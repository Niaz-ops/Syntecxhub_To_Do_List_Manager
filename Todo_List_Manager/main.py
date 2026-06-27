import json
import os

TASK_FILE = "tasks.json"

# ---------------- FILE HANDLING FUNCTIONS ---------------- #

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks):
    """
    Save tasks into JSON file.
    """

    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# ---------------- TASK MANAGEMENT FUNCTIONS ---------------- #

def add_task(tasks):

    task_name = input("\nEnter task name: ").strip()

    if task_name == "":
        print("❌ Task cannot be empty!")
        return

    new_task = {
        "id": len(tasks) + 1,
        "task": task_name,
        "status": "Pending"
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("✅ Task added successfully!")

def view_tasks(tasks):
   
    if not tasks:
        print("\nNo tasks available.")
        return
    print("\n========== YOUR TASKS ==========")
    for task in tasks:
        print(
            f"""
ID: {task['id']}
Task: {task['task']}
Status: {task['status']}
------------------------------
"""
        )


def complete_task(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return
    try:
        task_id = int(input("Enter task ID to complete: "))
        for task in tasks:
            if task["id"] == task_id:
                task["status"] = "Completed"
                save_tasks(tasks)
                print("✅ Task marked as completed!")
                return
        print("❌ Task not found.")
    except ValueError:
        print("❌ Please enter a valid number.")

def update_task_ids(tasks):
    for index, task in enumerate(tasks, start=1):
        task["id"] = index

def delete_task(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                update_task_ids(tasks)
                save_tasks(tasks)
                print("✅ Task deleted successfully!")
                return
        print("❌ Task not found.")
    except ValueError:
        print("❌ Please enter a valid number.")

# ---------------- MENU FUNCTION ---------------- #

def show_menu():

    print("""
==============================
     TO-DO LIST MANAGER
==============================

1. Add Task
2. View Tasks
3. Mark Task Complete
4. Delete Task
5. Exit

==============================
""")


# ---------------- MAIN PROGRAM ---------------- #

def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("\nThank you for using To-Do List Manager!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Program starts here
if __name__ == "__main__":
    main()