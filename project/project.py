"""Task Tracker — a command-line to-do manager.

CS50P final project. A small but complete productivity tool that lets you add,
list, complete, and remove tasks with priorities and optional due dates. Tasks
are persisted to a JSON file so they survive between runs.

Usage examples:
    python project.py add "Submit CS50P project" --priority high --due 2026-12-31
    python project.py list
    python project.py list --pending
    python project.py done 1
    python project.py remove 2
"""

import argparse
import json
import re
import sys
from datetime import date

PRIORITIES = {"low": 0, "medium": 1, "high": 2}
DEFAULT_STORE = "tasks.json"


def main():
    parser = build_parser()
    args = parser.parse_args()

    tasks = load_tasks(args.file)

    if args.command == "add":
        try:
            task = make_task(args.description, args.priority, args.due, tasks)
        except ValueError as error:
            sys.exit(str(error))
        tasks.append(task)
        save_tasks(tasks, args.file)
        print(f"Added task #{task['id']}: {task['description']}")
    elif args.command == "list":
        print(format_tasks(tasks, pending_only=args.pending))
    elif args.command == "done":
        if complete_task(tasks, args.id):
            save_tasks(tasks, args.file)
            print(f"Completed task #{args.id}")
        else:
            sys.exit(f"No task with id {args.id}")
    elif args.command == "remove":
        if remove_task(tasks, args.id):
            save_tasks(tasks, args.file)
            print(f"Removed task #{args.id}")
        else:
            sys.exit(f"No task with id {args.id}")
    else:
        parser.print_help()


def build_parser():
    parser = argparse.ArgumentParser(description="A simple command-line task tracker.")
    parser.add_argument("-f", "--file", default=DEFAULT_STORE, help="path to task store")
    sub = parser.add_subparsers(dest="command")

    add = sub.add_parser("add", help="add a new task")
    add.add_argument("description", help="what needs to be done")
    add.add_argument(
        "-p", "--priority", choices=PRIORITIES, default="medium", help="task priority"
    )
    add.add_argument("-d", "--due", default=None, help="due date as YYYY-MM-DD")

    lst = sub.add_parser("list", help="list tasks")
    lst.add_argument("--pending", action="store_true", help="only show incomplete tasks")

    done = sub.add_parser("done", help="mark a task complete")
    done.add_argument("id", type=int, help="id of the task to complete")

    rm = sub.add_parser("remove", help="remove a task")
    rm.add_argument("id", type=int, help="id of the task to remove")

    return parser


def make_task(description, priority, due, existing):
    """Build a validated task dict, assigning the next available id."""
    description = description.strip()
    if not description:
        raise ValueError("Task description may not be empty")
    if priority not in PRIORITIES:
        raise ValueError(f"Invalid priority: {priority}")
    if due is not None:
        due = validate_due(due)

    next_id = 1 + max((t["id"] for t in existing), default=0)
    return {
        "id": next_id,
        "description": description,
        "priority": priority,
        "due": due,
        "done": False,
    }


def validate_due(due):
    """Ensure a due date is YYYY-MM-DD and a real calendar date; return it."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", due):
        raise ValueError("Due date must be in YYYY-MM-DD format")
    year, month, day = (int(part) for part in due.split("-"))
    try:
        date(year, month, day)
    except ValueError:
        raise ValueError(f"{due} is not a valid calendar date")
    return due


def format_tasks(tasks, pending_only=False):
    """Return a human-readable, priority-sorted listing of tasks."""
    shown = [t for t in tasks if not (pending_only and t["done"])]
    if not shown:
        return "No tasks."

    shown = sorted(
        shown,
        key=lambda t: (t["done"], -PRIORITIES[t["priority"]], t["due"] or "9999-99-99"),
    )

    lines = []
    for t in shown:
        status = "x" if t["done"] else " "
        due = f" (due {t['due']})" if t["due"] else ""
        lines.append(
            f"[{status}] #{t['id']} {t['description']} <{t['priority']}>{due}"
        )
    return "\n".join(lines)


def complete_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            return True
    return False


def remove_task(tasks, task_id):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            tasks.pop(i)
            return True
    return False


def load_tasks(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks, path):
    with open(path, "w") as f:
        json.dump(tasks, f, indent=2)


if __name__ == "__main__":
    main()
