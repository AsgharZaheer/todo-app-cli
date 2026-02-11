"""Application use cases for CLI Todo App.

This module contains all use case implementations that orchestrate
domain logic and repository operations.
"""

from typing import List, Optional

from src.application.exceptions import TaskNotFoundError, ValidationError
from src.application.interfaces import ITaskRepository
from src.domain.entities import Task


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

    def execute(self, title: str, description: str = "", priority=None, tags=None) -> Task:
        """Execute add task use case.

        Args:
            title: Task title (required)
            description: Task description (optional)
            priority: Task priority (optional, default: MEDIUM)
            tags: List of tags (optional, default: [])

        Returns:
            Created Task entity with assigned ID

        Raises:
            ValidationError: If title, description, priority, or tags validation fails
        """
        from src.domain.entities import Priority

        try:
            # Create task entity (validation happens here)
            task = Task.create(title=title, description=description, priority=priority, tags=tags)

            # Persist via repository
            saved_task = self._repository.add(task)

            return saved_task

        except ValueError as e:
            # Convert domain validation errors to application exceptions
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
                priority=None, tags=None) -> Task:
        """Execute update task use case.

        Args:
            task_id: ID of task to update
            title: New title (optional, None = no change)
            description: New description (optional, None = no change)
            priority: New priority (optional, None = no change)
            tags: New tags list (optional, None = no change)

        Returns:
            Updated Task entity

        Raises:
            TaskNotFoundError: If task doesn't exist
            ValidationError: If validation fails or no fields provided
        """
        from src.domain.entities import Priority

        try:
            # Update via repository (validation happens in repository/entity)
            updated_task = self._repository.update(task_id, title=title, description=description,
                                                 priority=priority, tags=tags)

            return updated_task

        except ValueError as e:
            # Convert domain validation errors to application exceptions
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
