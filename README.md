# TaskFlowy

A minimalistic command-line task manager written in Python.

## Features

- Add tasks with descriptions
- List tasks (pending/completed)
- Mark tasks as complete
- Delete tasks
- Simple JSON storage

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/brucestudios/taskflowy.git
   cd taskflowy
   ```
2. Ensure you have Python 3.6+ installed.
3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies (none required beyond standard library).

## Usage

Run the script with `python taskflowy.py` or make it executable.

### Commands

- `add "<task description>"` - Add a new task
- `list` - Show all tasks
- `done <task_id>` - Mark task as completed
- `rm <task_id>` - Delete a task
- `help` - Show help

### Example

```bash
$ python taskflowy.py add "Buy groceries"
Added task: Buy groceries

$ python taskflowy.py list
[ ] 1: Buy groceries

$ python taskflowy.py done 1
Marked task 1 as completed.

$ python taskflowy.py list
[x] 1: Buy groceries
```

## License

MIT License - see the [LICENSE](LICENSE) file for details.
