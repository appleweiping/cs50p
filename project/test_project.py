import pytest

from project import (
    make_task,
    validate_due,
    format_tasks,
    complete_task,
    remove_task,
)


def test_make_task_assigns_incrementing_ids():
    tasks = []
    first = make_task("Write code", "high", None, tasks)
    assert first["id"] == 1
    tasks.append(first)
    second = make_task("Test code", "low", None, tasks)
    assert second["id"] == 2
    assert second["done"] is False
    assert second["priority"] == "low"


def test_make_task_rejects_empty_and_bad_priority():
    with pytest.raises(ValueError):
        make_task("   ", "high", None, [])
    with pytest.raises(ValueError):
        make_task("Something", "urgent", None, [])


def test_make_task_with_due():
    task = make_task("Ship it", "medium", "2026-12-31", [])
    assert task["due"] == "2026-12-31"


def test_validate_due():
    assert validate_due("2026-01-01") == "2026-01-01"
    with pytest.raises(ValueError):
        validate_due("12/31/2026")
    with pytest.raises(ValueError):
        validate_due("2026-13-01")  # month 13 does not exist
    with pytest.raises(ValueError):
        validate_due("2026-02-30")  # not a real calendar date


def test_format_tasks_empty():
    assert format_tasks([]) == "No tasks."


def test_format_tasks_sorts_by_priority_and_status():
    tasks = [
        {"id": 1, "description": "Low job", "priority": "low", "due": None, "done": False},
        {"id": 2, "description": "High job", "priority": "high", "due": None, "done": False},
        {"id": 3, "description": "Done job", "priority": "high", "due": None, "done": True},
    ]
    output = format_tasks(tasks)
    lines = output.splitlines()
    # High-priority pending task comes first; completed task sorts last.
    assert "High job" in lines[0]
    assert "Low job" in lines[1]
    assert "Done job" in lines[2]


def test_format_tasks_pending_only():
    tasks = [
        {"id": 1, "description": "Pending", "priority": "low", "due": None, "done": False},
        {"id": 2, "description": "Complete", "priority": "low", "due": None, "done": True},
    ]
    output = format_tasks(tasks, pending_only=True)
    assert "Pending" in output
    assert "Complete" not in output


def test_complete_task():
    tasks = [{"id": 1, "description": "x", "priority": "low", "due": None, "done": False}]
    assert complete_task(tasks, 1) is True
    assert tasks[0]["done"] is True
    assert complete_task(tasks, 99) is False


def test_remove_task():
    tasks = [
        {"id": 1, "description": "a", "priority": "low", "due": None, "done": False},
        {"id": 2, "description": "b", "priority": "low", "due": None, "done": False},
    ]
    assert remove_task(tasks, 1) is True
    assert len(tasks) == 1
    assert tasks[0]["id"] == 2
    assert remove_task(tasks, 99) is False
