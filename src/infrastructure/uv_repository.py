"""UV-based repository implementation for task storage.

This module implements the ITaskRepository interface using UV (User Variables)
for in-memory state management.
"""

from datetime import datetime
from typing import Dict, List, Optional, Tuple

from src.infrastructure import uv

from src.application.exceptions import TaskNotFoundError
from src.application.interfaces import ITaskRepository
from src.domain.entities import Task, Priority


class UVRepository(ITaskRepository):
    """UV-based implementation of ITaskRepository.

    Uses UV (User Variables) library for in-memory task storage with dictionary structure.
    Tasks are stored with integer keys (task IDs) and auto-incrementing ID generation.

    Storage Structure:
        {
            'tasks': {
                1: Task(...),
                2: Task(...),
                ...
            },
            'next_id': 3
        }

    Attributes:
        _tasks_key: UV key for tasks dictionary
        _next_id_key: UV key for next ID counter
    """

    def __init__(self):
        """Initialize UVRepository.

        Sets up UV storage structure if not already initialized.
        """
        self._tasks_key = 'tasks'
        self._next_id_key = 'next_id'

        # Initialize UV storage if not already set
        if not self._is_initialized():
            uv.set(self._tasks_key, {})
            uv.set(self._next_id_key, 1)
        else:
            # Migrate existing tasks to include priority and tags if needed
            self._migrate_tasks_if_needed()

    def add(self, task: Task) -> Task:
        """Add a new task to UV storage.

        Args:
            task: Task entity to add (id may be None)

        Returns:
            Task entity with assigned ID
        """
        # Get next ID and assign to task
        task_id = self.get_next_id()
        task.id = task_id

        # Get tasks dictionary
        tasks = uv.get(self._tasks_key)

        # Store task
        tasks[task_id] = task

        # Update UV storage
        uv.set(self._tasks_key, tasks)

        # Increment next ID
        uv.set(self._next_id_key, task_id + 1)

        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID from UV storage.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task entity if found, None otherwise
        """
        tasks = uv.get(self._tasks_key)
        return tasks.get(task_id)

    def get_all(self) -> List[Task]:
        """Retrieve all tasks from UV storage.

        Returns:
            List of all Task entities (may be empty)
        """
        tasks = uv.get(self._tasks_key)
        return list(tasks.values())

    def update(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
               priority=None, tags: Optional[List[str]] = None) -> Task:
        """Update an existing task in UV storage.

        Args:
            task_id: ID of the task to update
            title: New title (optional, None = no change)
            description: New description (optional, None = no change)
            priority: New priority (optional, None = no change)
            tags: New tags list (optional, None = no change)

        Returns:
            Updated Task entity

        Raises:
            TaskNotFoundError: If task with task_id doesn't exist
            ValueError: If no fields are provided for update
            ValueError: If validation fails
        """
        # Validate at least one field provided
        if title is None and description is None and priority is None and tags is None:
            raise ValueError("At least one field (title, description, priority, or tags) must be provided for update")

        # Get task
        task = self.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        # Update fields
        if title is not None:
            task.update_title(title)

        if description is not None:
            task.update_description(description)

        if priority is not None:
            task.update_priority(priority)

        if tags is not None:
            task.update_tags(tags)

        # Update UV storage
        tasks = uv.get(self._tasks_key)
        tasks[task_id] = task
        uv.set(self._tasks_key, tasks)

        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task from UV storage.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        tasks = uv.get(self._tasks_key)

        if task_id not in tasks:
            return False

        del tasks[task_id]
        uv.set(self._tasks_key, tasks)

        return True

    def toggle_complete(self, task_id: int) -> Task:
        """Toggle the completion status of a task in UV storage.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated Task entity with toggled completion status

        Raises:
            TaskNotFoundError: If task with task_id doesn't exist
        """
        # Get task
        task = self.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)

        # Toggle completion status
        task.toggle_complete()

        # Update UV storage
        tasks = uv.get(self._tasks_key)
        tasks[task_id] = task
        uv.set(self._tasks_key, tasks)

        return task

    def get_next_id(self) -> int:
        """Get the next available unique task ID.

        Returns:
            Next auto-incremented ID for a new task
        """
        return uv.get(self._next_id_key)

    def _is_initialized(self) -> bool:
        """Check if UV storage is already initialized.

        Returns:
            True if UV storage has been set up, False otherwise
        """
        try:
            tasks = uv.get(self._tasks_key)
            next_id = uv.get(self._next_id_key)
            return tasks is not None and next_id is not None
        except Exception:
            return False

    def clear(self) -> None:
        """Clear all tasks from UV storage.

        This method is primarily for testing purposes.
        """
        uv.set(self._tasks_key, {})
        uv.set(self._next_id_key, 1)

    def search(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title or description (case-insensitive).

        Args:
            keyword: Keyword to search for

        Returns:
            List of Task entities matching the keyword
        """
        keyword_lower = keyword.lower()
        tasks = self.get_all()

        return [
            task for task in tasks
            if keyword_lower in task.title.lower() or keyword_lower in task.description.lower()
        ]

    def filter_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[Priority] = None,
        tag: Optional[str] = None
    ) -> List[Task]:
        """Filter tasks by status, priority, and/or tag (AND logic).

        Args:
            status: Filter by completion status ("complete", "incomplete", or None)
            priority: Filter by priority level (Priority enum or None)
            tag: Filter by tag name (case-insensitive, or None)

        Returns:
            List of Task entities matching all criteria
        """
        tasks = self.get_all()

        # Apply status filter
        if status == "complete":
            tasks = [t for t in tasks if t.completed]
        elif status == "incomplete":
            tasks = [t for t in tasks if not t.completed]

        # Apply priority filter
        if priority:
            tasks = [t for t in tasks if t.priority == priority]

        # Apply tag filter (case-insensitive)
        if tag:
            tag_lower = tag.lower()
            tasks = [t for t in tasks if tag_lower in [tg.lower() for tg in t.tags]]

        return tasks

    def sort_tasks(
        self,
        tasks: List[Task],
        sort_by: str = "id",
        descending: bool = False
    ) -> List[Task]:
        """Sort tasks by specified field with ID as tiebreaker.

        Args:
            tasks: List of tasks to sort
            sort_by: Field to sort by ("id", "priority", "title", "created_at", "due_date")
            descending: Sort in descending order if True

        Returns:
            Sorted list of Task entities
        """
        if sort_by == "priority":
            priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
            key_func = lambda t: (priority_order.get(t.priority, 1), t.id)
        elif sort_by == "title":
            key_func = lambda t: (t.title.lower(), t.id)
        elif sort_by == "created_at":
            key_func = lambda t: (t.created_at, t.id)
        elif sort_by == "due_date":
            return self.sort_by_due_date(tasks, ascending=not descending)
        else:  # sort_by == "id"
            key_func = lambda t: t.id

        return sorted(tasks, key=key_func, reverse=descending)

    def sort_by_due_date(self, tasks: List[Task], ascending: bool = True) -> List[Task]:
        """Sort tasks by due date with custom priority.

        Sort order:
        1. Overdue tasks (earliest first)
        2. Future due dates (earliest first)
        3. Tasks with no due date (last)

        Args:
            tasks: List of tasks to sort
            ascending: Sort in ascending order (default True)

        Returns:
            Sorted list of tasks
        """
        max_date = datetime.max

        def sort_key(task: Task) -> Tuple[int, datetime]:
            if task.due_date is None:
                return (2, max_date)
            elif task.is_overdue():
                return (0, task.due_date)
            else:
                return (1, task.due_date)

        return sorted(tasks, key=sort_key, reverse=not ascending)

    def _migrate_tasks_if_needed(self) -> None:
        """Migrate existing tasks to include priority, tags, due_date, and recurrence_type fields.

        Adds default values to tasks created before intermediate/advanced features:
        - priority: Priority.MEDIUM
        - tags: []
        - due_date: None
        - recurrence_type: None

        This method is called automatically on repository initialization.
        """
        tasks = uv.get(self._tasks_key)
        migrated = False

        for task_id, task in tasks.items():
            if not hasattr(task, 'priority'):
                task.priority = Priority.MEDIUM
                migrated = True

            if not hasattr(task, 'tags') and not hasattr(task, '_tags'):
                task._tags = []
                migrated = True

            if not hasattr(task, 'due_date'):
                task.due_date = None
                migrated = True

            if not hasattr(task, 'recurrence_type'):
                task.recurrence_type = None
                migrated = True

        if migrated:
            uv.set(self._tasks_key, tasks)
