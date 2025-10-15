# simple_todo/todo.py

TASKS_FILE = "tasks.txt"

def load_tasks():
    """Read tasks from the file and return them as a list"""
    try:
        with open(TASKS_FILE, "r") as file:
            tasks = file.read().splitlines()
    except FileNotFoundError:
        tasks = []
    return tasks

def save_tasks(tasks):
    """Save tasks to the file"""
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks(tasks):
    """Display all tasks"""
    if not tasks:
        print("No tasks found.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task(tasks, task):
    """Add a new task"""
    tasks.append(task)
    print(f"Task '{task}' added!")

def delete_task(tasks, index):
    """Delete a task by its number"""
    try:
        removed = tasks.pop(index - 1)
        print(f"Task '{removed}' deleted!")
    except IndexError:
        print("Invalid task number.")

def main():
    """Main menu loop"""
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            new_task = input("Enter the new task: ")
            add_task(tasks, new_task)
            save_tasks(tasks)
        elif choice == '3':
            view_tasks(tasks)
            try:
                num = int(input("Enter task number to delete: "))
                delete_task(tasks, num)
                save_tasks(tasks)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '4':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
