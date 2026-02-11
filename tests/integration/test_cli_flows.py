"""Integration tests for CLI flows.

Tests complete user journeys end-to-end with real UV repository.
"""

import time
import pytest
from unittest.mock import patch
from io import StringIO
from datetime import datetime, timedelta

from src.application.use_cases import (
    AddTask, ViewTasks, UpdateTask, MarkComplete, DeleteTask,
    SearchTasks, FilterTasks, SortTasks, CheckDueTasks, HandleRecurrence
)
from src.infrastructure.uv_repository import UVRepository
from src.interface.cli import CLI


@pytest.fixture
def cli_app():
    """Provide a fully initialized CLI application for testing."""
    repository = UVRepository()

    add_task = AddTask(repository)
    view_tasks = ViewTasks(repository)
    update_task = UpdateTask(repository)
    mark_complete = MarkComplete(repository)
    delete_task = DeleteTask(repository)
    search_tasks = SearchTasks(repository)
    filter_tasks = FilterTasks(repository)
    sort_tasks = SortTasks(repository)
    check_due_tasks = CheckDueTasks(repository)
    handle_recurrence = HandleRecurrence(repository)

    return CLI(
        add_task=add_task,
        view_tasks=view_tasks,
        update_task=update_task,
        mark_complete=mark_complete,
        delete_task=delete_task,
        search_tasks=search_tasks,
        filter_tasks=filter_tasks,
        sort_tasks=sort_tasks,
        check_due_tasks=check_due_tasks,
        handle_recurrence=handle_recurrence,
    )


@pytest.fixture
def repository():
    """Provide a fresh UVRepository."""
    return UVRepository()


def _add_task_inputs(title, description="", priority="", tags="",
                     due_date="", due_time="", recurrence=""):
    """Generate input sequence for adding a task."""
    inputs = [
        "2",         # Add Task menu choice
        title,
        description,
        priority,    # Priority
        tags,        # Tags
        due_date,    # Due date
    ]
    if due_date:
        inputs.append(due_time)  # Due time (only prompted if due_date provided)
    inputs.append(recurrence)    # Recurrence
    inputs.append("")            # Press Enter to continue
    return inputs


class TestCLIAddAndViewFlow:
    """Test CLI add and view tasks flow."""

    def test_add_task_and_view(self, cli_app, monkeypatch):
        """Test adding a task with all fields and viewing it."""
        inputs = iter([
            *_add_task_inputs("Buy groceries", "Milk, eggs", "M", "shopping"),
            "1",   # View Tasks
            "",    # Press Enter
            "9",   # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully! ID: 1" in output
        assert "Buy groceries" in output

    def test_view_empty_task_list_shows_message(self, cli_app, monkeypatch):
        """Test viewing tasks when list is empty."""
        inputs = iter(["1", "", "9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "No tasks found" in output

    def test_add_task_with_empty_title_shows_error(self, cli_app, monkeypatch):
        """Test adding task with empty title shows validation error."""
        inputs = iter(["2", "", "", "9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Title cannot be empty" in output or "ERROR" in output


class TestCLIPriorityFlow:
    """Test CLI priority flow."""

    def test_add_task_with_priority(self, cli_app, monkeypatch):
        """Test adding task with priority."""
        inputs = iter([
            *_add_task_inputs("High priority task", "Important", "H", "work"),
            "1", "",  # View Tasks
            "9",      # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output
        assert "[H]" in output or "HIGH" in output

    def test_add_task_with_default_priority(self, cli_app, monkeypatch):
        """Test adding task with default priority."""
        inputs = iter([
            *_add_task_inputs("Default task", "Desc", "", ""),
            "9",
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output


class TestCLITagsFlow:
    """Test CLI tags flow."""

    def test_add_task_with_tags_and_view(self, cli_app, monkeypatch):
        """Test adding task with tags."""
        inputs = iter([
            *_add_task_inputs("Work task", "Project", "M", "work, urgent, client"),
            "1", "",  # View Tasks
            "9",      # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output

    def test_update_task_tags(self, cli_app, monkeypatch):
        """Test updating task tags."""
        inputs = iter([
            *_add_task_inputs("Task with tags", "Desc", "", "old1, old2"),
            "3",       # Update Task
            "1",       # Task ID
            "",        # Keep title
            "",        # Keep description
            "n",       # Don't update priority
            "y",       # Update tags
            "new1, new2",
            "n",       # Don't update due date
            "n",       # Don't update recurrence
            "",        # Press Enter
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task updated successfully" in output

    def test_add_task_with_multiple_tags(self, cli_app, monkeypatch):
        """Test adding task with multiple tags."""
        inputs = iter([
            *_add_task_inputs("Multi-tag", "Desc", "H", "tag1, tag2, tag3"),
            "9",
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output


class TestCLIMenuNavigation:
    """Test CLI menu navigation and error handling."""

    def test_invalid_menu_choice_shows_error(self, cli_app, monkeypatch):
        """Test invalid menu choice displays error."""
        inputs = iter(["99", "9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Invalid choice" in output or "ERROR" in output

    def test_non_numeric_menu_choice_shows_error(self, cli_app, monkeypatch):
        """Test non-numeric menu input displays error."""
        inputs = iter(["abc", "9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Invalid input" in output or "ERROR" in output

    def test_exit_displays_goodbye_message(self, cli_app, monkeypatch):
        """Test exit displays goodbye message."""
        inputs = iter(["9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Thank you" in output or "Goodbye" in output


class TestCLIUpdateFlow:
    """Test CLI update task flow."""

    def test_update_task_title(self, cli_app, monkeypatch):
        """Test updating task title."""
        inputs = iter([
            *_add_task_inputs("Original Title", "Description"),
            "3",       # Update Task
            "1",       # Task ID
            "Updated Title",
            "",        # Keep description
            "n",       # Don't update priority
            "n",       # Don't update tags
            "n",       # Don't update due date
            "n",       # Don't update recurrence
            "",        # Press Enter
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task updated successfully" in output
        assert "Updated Title" in output


class TestCLIMarkCompleteFlow:
    """Test CLI mark complete flow."""

    def test_mark_task_complete(self, cli_app, monkeypatch):
        """Test marking task complete."""
        inputs = iter([
            *_add_task_inputs("Test Task", "Desc"),
            "5",       # Mark as Complete
            "1",       # Task ID
            "",        # Press Enter
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task status updated" in output


class TestCLIDeleteFlow:
    """Test CLI delete task flow."""

    def test_delete_task(self, cli_app, monkeypatch):
        """Test deleting a task."""
        inputs = iter([
            *_add_task_inputs("Task to Delete", ""),
            "4",       # Delete Task
            "1",       # Task ID
            "",        # Press Enter
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task deleted successfully" in output


class TestCLIEdgeCases:
    """Test CLI edge case handling."""

    def test_update_nonexistent_task(self, cli_app, monkeypatch):
        """Test updating non-existent task shows error."""
        inputs = iter([
            "3",      # Update Task
            "999",    # Non-existent ID
            "Title",
            "",
            "n", "n", "n", "n",
            "",       # Press Enter
            "9",      # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "not found" in output.lower() or "error" in output.lower()

    def test_mark_complete_nonexistent_task(self, cli_app, monkeypatch):
        """Test marking non-existent task shows error."""
        inputs = iter(["5", "999", "", "9"])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "not found" in output.lower() or "error" in output.lower()


class TestCLIDueDateFlow:
    """T029 [US1] Integration test for CLI due date flow."""

    def test_add_task_with_due_date(self, cli_app, monkeypatch):
        """Test adding a task with a due date."""
        inputs = iter([
            *_add_task_inputs("Submit report", "Q1 report", "H", "work",
                              due_date="2026-12-15", due_time="17:00"),
            "1", "",  # View Tasks
            "9",      # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully! ID: 1" in output
        assert "Dec" in output or "12" in output

    def test_add_task_without_due_date(self, cli_app, monkeypatch):
        """Test adding a task without due date."""
        inputs = iter([
            *_add_task_inputs("Flexible task", "No deadline"),
            "9",
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output

    def test_sort_by_due_date(self, repository):
        """Test sorting tasks by due date via repository directly."""
        from src.domain.entities import Task as TaskEntity

        # Add tasks with varied due dates
        far = TaskEntity.create(title="Far away", due_date=datetime(2030, 12, 31))
        repository.add(far)
        soon = TaskEntity.create(title="Soon", due_date=datetime(2026, 3, 1))
        repository.add(soon)
        no_date = TaskEntity.create(title="No date")
        repository.add(no_date)
        overdue = TaskEntity.create(title="Overdue", due_date=datetime(2020, 1, 1))
        repository.add(overdue)

        tasks = repository.get_all()
        sorted_tasks = repository.sort_by_due_date(tasks)

        # Overdue first, then soon, then far, then no date
        assert sorted_tasks[0].title == "Overdue"
        assert sorted_tasks[1].title == "Soon"
        assert sorted_tasks[2].title == "Far away"
        assert sorted_tasks[3].title == "No date"


class TestCLIRecurringTaskFlow:
    """T056 [US3] Integration test for CLI recurring task flow."""

    def test_add_recurring_task(self, cli_app, monkeypatch):
        """Test adding a daily recurring task."""
        inputs = iter([
            *_add_task_inputs("Daily standup", "Meeting notes", "M", "work",
                              due_date="2026-03-01", due_time="", recurrence="daily"),
            "9",
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output
        assert "Daily" in output

    def test_complete_recurring_task_creates_next_instance(self, cli_app, monkeypatch):
        """Test completing recurring task creates next instance."""
        inputs = iter([
            *_add_task_inputs("Daily report", "Write report", "M", "",
                              due_date="2026-03-01", due_time="", recurrence="daily"),
            "5",       # Mark as Complete
            "1",       # Task ID
            "",        # Press Enter
            "1", "",   # View Tasks
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task status updated" in output
        assert "Next occurrence created! ID: 2" in output

    def test_recurring_task_without_due_date_shows_error(self, cli_app, monkeypatch):
        """Test that recurring task without due date shows error."""
        inputs = iter([
            "2",       # Add Task
            "No date recurring",
            "",        # Description
            "",        # Priority
            "",        # Tags
            "",        # No due date
            "daily",   # Recurrence
            "",        # Press Enter
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "must have a due date" in output.lower() or "error" in output.lower()


class TestCLIBackwardCompatibility:
    """T061 Integration test for backward compatibility."""

    def test_tasks_without_due_dates_work(self, cli_app, monkeypatch):
        """Test that tasks without due dates work unchanged."""
        inputs = iter([
            *_add_task_inputs("Old style task", "No due date", "H", "work"),
            "1", "",   # View Tasks
            "5", "1", "",  # Mark Complete
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output
        assert "Old style task" in output
        assert "Task status updated" in output


class TestCLICombinedOperations:
    """T060 Integration test for combined operations."""

    def test_priority_tags_due_date_recurrence_together(self, cli_app, monkeypatch):
        """Test task with priority + tags + due date + recurrence."""
        inputs = iter([
            *_add_task_inputs("Full featured task", "All fields", "H",
                              "work, urgent",
                              due_date="2026-06-15", due_time="14:30",
                              recurrence="weekly"),
            "1", "",   # View Tasks
            "9",       # Exit
        ])
        monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))

        output_buffer = StringIO()
        monkeypatch.setattr('sys.stdout', output_buffer)
        cli_app.start()
        output = output_buffer.getvalue()

        assert "Task created successfully!" in output
        assert "Full featured task" in output


class TestCLIPerformance:
    """T062 Performance test."""

    def test_notification_check_performance(self, repository):
        """Test notification check for 1000 tasks completes quickly."""
        check_due = CheckDueTasks(repository)
        from src.domain.entities import Task as TaskEntity

        # Add 1000 tasks with varied due dates
        today_midnight = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        for i in range(1000):
            due = today_midnight + timedelta(days=i - 500)
            task = TaskEntity.create(title=f"Task {i}", due_date=due)
            repository.add(task)

        start = time.time()
        result = check_due.execute()
        elapsed = (time.time() - start) * 1000  # ms

        assert elapsed < 500  # Should complete within 500ms
        assert len(result.overdue) > 0
        assert len(result.due_today) > 0

    def test_sort_by_due_date_performance(self, repository):
        """Test sort by due date for 1000 tasks completes quickly."""
        from src.domain.entities import Task as TaskEntity

        for i in range(1000):
            due = datetime.now() + timedelta(days=i - 500) if i % 3 != 0 else None
            task = TaskEntity.create(title=f"Task {i}", due_date=due)
            repository.add(task)

        tasks = repository.get_all()
        start = time.time()
        sorted_tasks = repository.sort_by_due_date(tasks)
        elapsed = (time.time() - start) * 1000

        assert elapsed < 500
        assert len(sorted_tasks) == 1000
