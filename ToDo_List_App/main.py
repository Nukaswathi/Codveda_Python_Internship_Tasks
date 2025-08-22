import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Add a task
def add_task(title):
    tasks = load_tasks()
    tasks.append({"title": title, "status": "pending"})
    save_tasks(tasks)
    print(f"Task '{title}' added!")

# View all tasks
def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task['title']} - {task['status']}")

# Delete a task
def delete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        save_tasks(tasks)
        print(f"Task '{removed['title']}' deleted!")
    else:
        print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")

# Mark a task as done
def mark_done(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["status"] = "done"
        save_tasks(tasks)
        print(f"Task '{tasks[index]['title']}' marked as done!")
    else:
        print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")

# Main menu
def main():
    while True:
        print("\nTo-Do List Menu")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Done")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            add_task(title)
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            try:
                index = int(input("Enter task number to delete: ")) - 1
                delete_task(index)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            view_tasks()
            try:
                index = int(input("Enter task number to mark done: ")) - 1
                mark_done(index)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
