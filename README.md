# Task Manager

A command-line app in Python for managing a team's tasks: add, update, delete and complete tasks, and see who is working on what.

I built it as part of learning Python on my own.

## Features

- Add, update, delete and complete tasks
- Each task has an ID, a name, an employee and a status (open or completed)
- Show all tasks with their status
- Input checks: empty names and invalid IDs are rejected

## How to run

You need Python 3.10 or newer.

```
python task_manager.py
```

Then choose an action from the menu:

```
====Task list====
1. Add task
2. Update task
3. Delete task
4. Show all tasks
5. Complete task
Q. Exit
```

## How the code is organized

- **Task logic** (`add_task`, `update_task`, `delete_task`, `complete_task`, `find_task`) works only on the list of tasks and returns `True` or `False`. It never reads input or prints, so the logic is kept apart from the screen.
- **Validation** (`validate_task_name`, `validate_employee_name`, `validate_id`) checks the input before any change.
- **The menu** (`main`) handles everything the user types and sees.

## What I practiced

- Functions, lists and dictionaries
- Type hints
- Input validation
- Keeping the logic separate from input and output
