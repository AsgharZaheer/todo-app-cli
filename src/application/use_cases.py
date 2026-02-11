"""Application use cases for CLI Todo App.

This module contains all use case implementations that orchestrate
domain logic and repository operations.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from src.application.exceptions import TaskNotFoundError, ValidationError
from src.application.interfaces import ITaskRepository
from src.domain.entities import Task


@dataclass
class DueTasksResult:
    """Result object for due task categorization."""
    overdue: List[Task] = field(default_factory=list)
    due_today: List[Task] = field(default_factory=list)
    due_tomorrow: List[Task] = field(default_factory=list)


class AddTask:
    """Use case for adding a new task.

    Validates input, creates Task entity, and persists via repository.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize AddTask use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self, title: str, description: str = "", priority=None, tags=None,
                due_date: Optional[datetime] = None, recurrence_type: Optional[str] = None) -> Task:
        """Execute add task use case.

        Args:
            title: Task title (required)
            description: Task description (optional)
            priority: Task priority (optional, default: MEDIUM)
            tags: List of tags (optional, default: [])
            due_date: Due date with optional time (optional)
            recurrence_type: Recurrence frequency (optional)

        Returns:
            Created Task entity with assigned ID

        Raises:
            ValidationError: If validation fails
        """
        try:
            task = Task.create(title=title, description=description, priority=priority,
                               tags=tags, due_date=due_date, recurrence_type=recurrence_type)
            saved_task = self._repository.add(task)
            return saved_task

        except ValueError as e:
            raise ValidationError(field="task", message=str(e))


class ViewTasks:
    """Use case for viewing all tasks.

    Retrieves all tasks from repository and returns them.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize ViewTasks use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self) -> List[Task]:
        """Execute view tasks use case.

        Returns:
            List of all Task entities (may be empty)

        Raises:
            No exceptions
        """
        return self._repository.get_all()


class UpdateTask:
    """Use case for updating an existing task.

    Updates task title, description, priority, and/or tags via repository.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize UpdateTask use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                priority=None, tags=None, due_date=None, recurrence_type=None,
                update_due_date: bool = False, update_recurrence: bool = False) -> Task:
        """Execute update task use case.

        Args:
            task_id: ID of task to update
            title: New title (optional, None = no change)
            description: New description (optional, None = no change)
            priority: New priority (optional, None = no change)
            tags: New tags list (optional, None = no change)
            due_date: New due date (optional)
            recurrence_type: New recurrence type (optional)
            update_due_date: Whether to update due_date field (allows setting to None)
            update_recurrence: Whether to update recurrence_type field (allows setting to None)

        Returns:
            Updated Task entity

        Raises:
            TaskNotFoundError: If task doesn't exist
            ValidationError: If validation fails or no fields provided
        """
        try:
            has_update = (title is not None or description is not None or
                          priority is not None or tags is not None or
                          update_due_date or update_recurrence)

            if not has_update:
                raise ValueError("At least one field must be provided for update")

            # Get the task first
            task = self._repository.get(task_id)
            if task is None:
                raise TaskNotFoundError(task_id)

            # Update standard fields via repository if any provided
            has_standard = (title is not None or description is not None or
                            priority is not None or tags is not None)
            if has_standard:
                task = self._repository.update(task_id, title=title, description=description,
                                               priority=priority, tags=tags)

            # Update due date and recurrence directly on entity
            if update_due_date:
                task.update_due_date(due_date)
            if update_recurrence:
                task.update_recurrence(recurrence_type)

            return task

        except ValueError as e:
            raise ValidationError(field="task", message=str(e))


class MarkComplete:
    """Use case for marking a task as complete/incomplete (toggle).

    Toggles task completion status via repository.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize MarkComplete use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self, task_id: int) -> Task:
        """Execute mark complete use case.

        Args:
            task_id: ID of task to toggle

        Returns:
            Updated Task entity with toggled completion status

        Raises:
            TaskNotFoundError: If task doesn't exist
        """
        # Toggle completion via repository
        updated_task = self._repository.toggle_complete(task_id)

        return updated_task


class DeleteTask:
    """Use case for deleting a task.

    Permanently removes task from repository.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize DeleteTask use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self, task_id: int) -> bool:
        """Execute delete task use case.

        Args:
            task_id: ID of task to delete

        Returns:
            True if task was deleted, False if task not found

        Raises:
            No exceptions
        """
        return self._repository.delete(task_id)


class SearchTasks:
    """Use case for searching tasks by keyword.

    Searches tasks in repository by keyword in title or description.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize SearchTasks use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(self, keyword: str) -> List[Task]:
        """Execute search tasks use case.

        Args:
            keyword: Keyword to search for (case-insensitive)

        Returns:
            List of Task entities matching the keyword

        Raises:
            No exceptions
        """
        return self._repository.search(keyword)


class FilterTasks:
    """Use case for filtering tasks by criteria.

    Filters tasks in repository by status, priority, and/or tag.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize FilterTasks use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tag: Optional[str] = None
    ) -> List[Task]:
        """Execute filter tasks use case.

        Args:
            status: Filter by completion status ("complete", "incomplete", or None for all)
            priority: Filter by priority level (HIGH, MEDIUM, LOW, or None for all)
            tag: Filter by tag name (case-insensitive, or None for all)

        Returns:
            List of Task entities matching all filter criteria (AND logic)

        Raises:
            No exceptions
        """
        from src.domain.entities import Priority

        # Convert priority string to enum if provided
        priority_enum = None
        if priority:
            try:
                priority_enum = Priority[priority.upper()]
            except KeyError:
                # If invalid priority string, ignore it
                priority_enum = None

        return self._repository.filter_tasks(status=status, priority=priority_enum, tag=tag)


class SortTasks:
    """Use case for sorting tasks by criteria.

    Sorts tasks in repository by specified field.
    """

    def __init__(self, repository: ITaskRepository):
        """Initialize SortTasks use case.

        Args:
            repository: Task repository implementation
        """
        self._repository = repository

    def execute(
        self,
        tasks: List[Task],
        sort_by: str = "id",
        descending: bool = False
    ) -> List[Task]:
        """Execute sort tasks use case.

        Args:
            tasks: List of tasks to sort
            sort_by: Field to sort by ("id", "priority", "title", "created_at")
            descending: Sort in descending order if True

        Returns:
            Sorted list of Task entities

        Raises:
            No exceptions
        """
        return self._repository.sort_tasks(tasks, sort_by, descending)


class CheckDueTasks:
    """Use case for checking due tasks and generating notifications.

    Categorizes incomplete tasks by urgency: overdue, due today, due tomorrow.
    """

    def __init__(self, repository: ITaskRepository):
        self._repository = repository

    def execute(self) -> DueTasksResult:
        """Execute check due tasks use case.

        Returns:
            DueTasksResult with categorized task lists
        """
        tasks = self._repository.get_all()
        result = DueTasksResult()

        for task in tasks:
            if task.completed or task.due_date is None:
                continue

            if task.is_overdue():
                result.overdue.append(task)
            elif task.is_due_today():
                result.due_today.append(task)
            elif task.is_due_tomorrow():
                result.due_tomorrow.append(task)

        return result


class HandleRecurrence:
    """Use case for handling recurring task completion.

    When a recurring task is marked complete, generates the next instance.
    """

    def __init__(self, repository: ITaskRepository):
        self._repository = repository

    def execute(self, task: Task) -> Optional[Task]:
        """Execute handle recurrence use case.

        Args:
            task: The completed recurring task

        Returns:
            New task instance with next due date, or None if not recurring
        """
        if task.recurrence_type is None:
            return None

        next_due_date = task.calculate_next_due_date()
        if next_due_date is None:
            return None

        new_task = Task.create(
            title=task.title,
            description=task.description,
            priority=task.priority,
            tags=task.tags,
            due_date=next_due_date,
            recurrence_type=task.recurrence_type,
        )

        saved_task = self._repository.add(new_task)
        return saved_task
