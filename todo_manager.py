import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("⚠ Error: Task file corrupted. Starting fresh.")
        return []
    except Exception as e:
        print(f"⚠ Error reading file: {e}")
        return []


def save_tasks(tasks):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print(f"⚠ Error saving file: {e}")



def add_task(tasks, title, due_date=None, tags=None):
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "completed": False,
        "due_date": due_date,
        "tags": tags or []
    }
    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added successfully.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\n------ YOUR TASKS ------")
    for task in tasks:
        status = "✔ Done" if task["completed"] else "✖ Pending"
        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Status: {status}")
        print(f"Due Date: {task['due_date'] if task['due_date'] else 'N/A'}")
        print(f"Tags: {', '.join(task['tags']) if task['tags'] else 'None'}")


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("🗑 Task deleted successfully.")
            return
    print("❌ Task ID not found.")


def mark_task_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("✔ Task marked as completed.")
            return
    print("❌ Task ID not found.")



def get_valid_date():
    date_str = input("Enter due date (YYYY-MM-DD) or leave blank: ").strip()
    if date_str == "":
        return None
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return date_str
    except ValueError:
        print("Invalid date format. Skipping due date.")
        return None


def get_tags():
    tags_input = input("Enter tags separated by comma or leave blank: ").strip()
    if tags_input == "":
        return []
    return [tag.strip() for tag in tags_input.split(",")]




def display_menu():
    print("\n========== TO-DO LIST MANAGER ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Done")
    print("5. Exit")
    print("=======================================")



def main():
    tasks = load_tasks()

    while True:
        display_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("❌ Task title cannot be empty.")
                continue
            due_date = get_valid_date()
            tags = get_tags()
            add_task(tasks, title, due_date, tags)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            try:
                task_id = int(input("Enter Task ID to delete: "))
                delete_task(tasks, task_id)
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "4":
            try:
                task_id = int(input("Enter Task ID to mark as done: "))
                mark_task_done(tasks, task_id)
            except ValueError:
                print("❌ Please enter a valid number.")

        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please select 1-5.")



if __name__ == "__main__":
    main()
