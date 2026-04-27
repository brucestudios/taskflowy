#!/usr/bin/env python3
"""
TaskFlowy - A minimalistic command-line task manager.

Usage:
  taskflowy.py add "<task description>"
  taskflowy.py list
  taskflowy.py done <task_id>
  taskflowy.py rm <task_id>
  taskflowy.py help
"""

import json
import os
import sys

DATA_FILE = "tasks.json"

def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(DATA_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    """Add a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task: {description}")

def list_tasks():
    """List all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{status} {task['id']}: {task['description']}")

def complete_task(task_id):
    """Mark a task as completed."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Marked task {task_id} as completed.")
            return
    print(f"Task {task_id} not found.")

def remove_task(task_id):
    """Remove a task."""
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[i]
            # Re-index IDs
            for j, t in enumerate(tasks):
                t["id"] = j + 1
            save_tasks(tasks)
            print(f"Removed task {task_id}.")
            return
    print(f"Task {task_id} not found.")

def show_help():
    """Show help message."""
    print(__doc__)

def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a task description.")
            print('Usage: taskflowy.py add "<task description>"')
            return
        description = " ".join(sys.argv[2:])
        add_task(description)
    elif command == "list":
        list_tasks()
    elif command == "done":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID.")
            print('Usage: taskflowy.py done <task_id>')
            return
        try:
            task_id = int(sys.argv[2])
            complete_task(task_id)
        except ValueError:
            print("Error: Task ID must be an integer.")
    elif command == "rm":
        if len(sys.argv) < 3:
            print("Error: Please provide a task ID.")
            print('Usage: taskflowy.py rm <task_id>')
            return
        try:
            task_id = int(sys.argv[2])
            remove_task(task_id)
        except ValueError:
            print("Error: Task ID must be an integer.")
    elif command == "help":
        show_help()
    else:
        print(f"Unknown command: {command}")
        show_help()

if __name__ == "__main__":
    main()