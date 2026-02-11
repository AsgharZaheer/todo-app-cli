"""Repository interfaces for CLI Todo App.

This module defines abstract interfaces for data persistence.
Implementations are provided in the infrastructure layer.
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities import Task, Priority


class ITaskRepository(ABC):
    """Abstract interface for task storage operations.

    This interface defines the contract for task persistence.
    Implementations handle the actual storage mechanism (UV, PostgreSQL, etc.).

    All methods should be implemented by concrete repository classes.
    """

    @abstractmethod
    def add(self, task: Task) -> Task:
        """Add a new task to the repository.

        Args:
            task: Task entity to add (id may be None)

        Returns:
            Task entity with assigned ID

        Raises:
            No exceptions (always succeeds for valid Task)
        """
        pass

    @abstractmethod
    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task entity if found, None otherwise

        Raises:
            No exceptions (returns None for non-existent ID)
        """
        pass

    @abstractmethod
    def get_all(self) -> List[Task]:
        """Retrieve all tasks from the repository.

        Returns:
            List of all Task entities (may be empty)

        Raises:
            No exceptions (returns empty list if no tasks)
        """
        pass

    @abstractmethod
    def update(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
               priority=None, tags: Optional[List[str]] = None) -> Task:
        """Update an existing task.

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
            ValueError: If validation fails (empty title, length violations)
        """
        pass

    @abstractmethod
    def delete(self, task_id: int) -> bool:
        """Delete a task from the repository.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found

        Raises:
            No exceptions (returns False for non-existent ID)
        """
        pass

    @abstractmethod
    def toggle_complete(self, task_id: int) -> Task:
        """Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated Task entity with toggled completion status

        Raises:
            TaskNotFoundError: If task with task_id doesn't exist
        """
        pass

    @abstractmethod
    def get_next_id(self) -> int:
        """Get the next available unique task ID.

        Returns:
            Next auto-incremented ID for a new task

        Raises:
            No exceptions
        """
        pass

    @abstractmethod
    def search(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title or description.

        Args:
            keyword: Keyword to search for (case-insensitive)

        Returns:
            List of Task entities matching the keyword

        Raises:
            No exceptions (returns empty list if no matches)
        """
        pass

    @abstractmethod
    def filter_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[Priority] = None,
        tag: Optional[str] = None
    ) -> List[Task]:
        """Filter tasks by status, priority, and/or tag.

        Args:
            status: Filter by completion status ("complete", "incomplete", or None for all)
            priority: Filter by priority level (Priority enum or None for all)
            tag: Filter by tag name (case-insensitive, or None for all)

        Returns:
            List of Task entities matching all filter criteria (AND logic)

        Raises:
            No exceptions (returns empty list if no matches)
        """
        pass

    @abstractmethod
    def sort_tasks(
        self,
        tasks: List[Task],
        sort_by: str = "id",
        descending: bool = False
    ) -> List[Task]:
        """Sort tasks by specified field with ID as tiebreaker.

        Args:
            tasks: List of tasks to sort
            sort_by: Field to sort by ("id", "priority", "title", "created_at")
            descending: Sort in descending order if True

        Returns:
            Sorted list of Task entities

        Raises:
            No exceptions (invalid sort_by defaults to "id")
        """
        pass
