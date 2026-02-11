"""Pytest configuration and shared fixtures for CLI Todo App tests.

This module provides:
- UV setup/teardown fixtures
- Mock repository fixtures
- Test data generators
"""

from datetime import datetime, timezone
from typing import Dict, List, Optional
from unittest.mock import Mock

import pytest

from src.infrastructure import uv
from src.application.interfaces import ITaskRepository
from src.domain.entities import Task, Priority
from src.infrastructure.uv_repository import UVRepository


@pytest.fixture(autouse=True)
def reset_uv():
    """Reset UV storage before each test.

    This fixture runs automatically before every test to ensure clean state.
    """
    # Clear UV storage
    try:
        uv.set('tasks', {})
        uv.set('next_id', 1)
    except Exception:
        # UV not initialized yet, that's fine
        pass

    yield

    # Cleanup after test
    try:
        uv.set('tasks', {})
        uv.set('next_id', 1)
    except Exception:
        pass


@pytest.fixture
def uv_repository() -> UVRepository:
    """Provide a fresh UVRepository instance for testing.

    Returns:
        Initialized UVRepository with empty storage
    """
    return UVRepository()


@pytest.fixture
def mock_repository() -> Mock:
    """Provide a mock ITaskRepository for use case testing.

    Returns:
        Mock object with ITaskRepository interface
    """
    mock_repo = Mock(spec=ITaskRepository)

    # Set up default return values
    mock_repo.get_next_id.return_value = 1
    mock_repo.get_all.return_value = []

    return mock_repo


@pytest.fixture
def sample_task() -> Task:
    """Provide a sample Task entity for testing.

    Returns:
        Task with predefined values
    """
    return Task(
        id=1,
        title="Sample Task",
        description="This is a sample task for testing",
        completed=False,
        priority=Priority.MEDIUM,
        tags=["test", "sample"],
        created_at=datetime(2026, 2, 8, 10, 0, 0, tzinfo=timezone.utc),
        updated_at=datetime(2026, 2, 8, 10, 0, 0, tzinfo=timezone.utc)
    )


@pytest.fixture
def sample_tasks() -> List[Task]:
    """Provide a list of sample Tasks for testing.

    Returns:
        List of 3 Task entities with different properties
    """
    return [
        Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            completed=False,
            priority=Priority.HIGH,
            tags=["shopping", "home"],
            created_at=datetime(2026, 2, 8, 10, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 2, 8, 10, 0, 0, tzinfo=timezone.utc)
        ),
        Task(
            id=2,
            title="Write report",
            description="Q4 financial summary",
            completed=True,
            priority=Priority.MEDIUM,
            tags=["work", "reports"],
            created_at=datetime(2026, 2, 8, 11, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 2, 8, 12, 0, 0, tzinfo=timezone.utc)
        ),
        Task(
            id=3,
            title="Call dentist",
            description="",
            completed=False,
            priority=Priority.LOW,
            tags=[],
            created_at=datetime(2026, 2, 8, 13, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 2, 8, 13, 0, 0, tzinfo=timezone.utc)
        )
    ]


@pytest.fixture
def populated_repository(uv_repository: UVRepository, sample_tasks: List[Task]) -> UVRepository:
    """Provide a UVRepository pre-populated with sample tasks.

    Args:
        uv_repository: Fresh UVRepository instance
        sample_tasks: Sample tasks to add

    Returns:
        UVRepository containing sample tasks
    """
    for task in sample_tasks:
        # Remove ID so repository can assign it
        task_without_id = Task(
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        uv_repository.add(task_without_id)

    return uv_repository


def create_task(**kwargs) -> Task:
    """Helper function to create Task entities with custom attributes.

    Args:
        **kwargs: Task attributes to override defaults

    Returns:
        Task entity with specified attributes
    """
    defaults = {
        'title': 'Test Task',
        'description': 'Test description',
        'completed': False,
    }
    defaults.update(kwargs)
    return Task(**defaults)
