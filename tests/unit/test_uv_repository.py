"""Unit tests for UV repository implementation.

Tests UVRepository integration with UV state management.
"""

import pytest

from src.infrastructure import uv
from src.application.exceptions import TaskNotFoundError
from src.domain.entities import Task
from src.infrastructure.uv_repository import UVRepository


class TestUVRepositoryAdd:
    """Test UVRepository add operations."""

    def test_add_task_assigns_id_and_stores_in_uv(self, uv_repository):
        """T016 [US1]: Test add operation assigns ID and stores task."""
        task = Task.create(title="Buy groceries", description="Milk, eggs")

        result = uv_repository.add(task)

        assert result.id == 1
        assert result.title == "Buy groceries"
        assert result.description == "Milk, eggs"

        # Verify stored in UV
        tasks = uv.get('tasks')
        assert 1 in tasks
        assert tasks[1].title == "Buy groceries"

    def test_add_multiple_tasks_increments_ids(self, uv_repository):
        """Test that adding multiple tasks increments IDs correctly."""
        task1 = Task.create(title="Task 1")
        task2 = Task.create(title="Task 2")
        task3 = Task.create(title="Task 3")

        result1 = uv_repository.add(task1)
        result2 = uv_repository.add(task2)
        result3 = uv_repository.add(task3)

        assert result1.id == 1
        assert result2.id == 2
        assert result3.id == 3

    def test_add_task_updates_next_id_counter(self, uv_repository):
        """Test that add operation updates next_id counter in UV."""
        task = Task.create(title="Task")

        uv_repository.add(task)

        next_id = uv.get('next_id')
        assert next_id == 2


class TestUVRepositoryGet:
    """Test UVRepository get operations."""

    def test_get_existing_task_returns_task(self, populated_repository):
        """T016 [US1]: Test get operation returns existing task."""
        task = populated_repository.get(1)

        assert task is not None
        assert task.id == 1
        assert task.title == "Buy groceries"

    def test_get_nonexistent_task_returns_none(self, uv_repository):
        """Test get operation returns None for non-existent task."""
        task = uv_repository.get(999)

        assert task is None


class TestUVRepositoryGetAll:
    """Test UVRepository get_all operations."""

    def test_get_all_returns_all_tasks(self, populated_repository):
        """T016 [US1]: Test get_all returns all stored tasks."""
        tasks = populated_repository.get_all()

        assert len(tasks) == 3
        assert all(isinstance(task, Task) for task in tasks)

    def test_get_all_returns_empty_list_when_no_tasks(self, uv_repository):
        """Test get_all returns empty list when repository is empty."""
        tasks = uv_repository.get_all()

        assert tasks == []


class TestUVRepositoryUpdate:
    """Test UVRepository update operations."""

    def test_update_task_title_updates_in_uv(self, populated_repository):
        """Test update operation modifies task title in UV."""
        updated_task = populated_repository.update(1, title="Buy organic groceries")

        assert updated_task.title == "Buy organic groceries"

        # Verify updated in UV
        tasks = uv.get('tasks')
        assert tasks[1].title == "Buy organic groceries"

    def test_update_task_description_updates_in_uv(self, populated_repository):
        """Test update operation modifies task description in UV."""
        updated_task = populated_repository.update(1, description="Updated description")

        assert updated_task.description == "Updated description"

    def test_update_both_title_and_description(self, populated_repository):
        """Test update operation can modify both title and description."""
        updated_task = populated_repository.update(
            1,
            title="New Title",
            description="New Description"
        )

        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task_raises_task_not_found(self, uv_repository):
        """Test update operation raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            uv_repository.update(999, title="New Title")

        assert exc_info.value.task_id == 999

    def test_update_with_no_fields_raises_value_error(self, populated_repository):
        """Test update operation requires at least one field."""
        with pytest.raises(ValueError, match="At least one field"):
            populated_repository.update(1)


class TestUVRepositoryDelete:
    """Test UVRepository delete operations."""

    def test_delete_existing_task_removes_from_uv(self, populated_repository):
        """Test delete operation removes task from UV storage."""
        result = populated_repository.delete(1)

        assert result is True

        # Verify removed from UV
        tasks = uv.get('tasks')
        assert 1 not in tasks

    def test_delete_nonexistent_task_returns_false(self, uv_repository):
        """Test delete operation returns False for non-existent task."""
        result = uv_repository.delete(999)

        assert result is False

    def test_delete_does_not_reuse_ids(self, uv_repository):
        """Test that deleted task IDs are not reused."""
        task1 = uv_repository.add(Task.create(title="Task 1"))
        task2 = uv_repository.add(Task.create(title="Task 2"))

        uv_repository.delete(1)

        task3 = uv_repository.add(Task.create(title="Task 3"))

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3  # Not reusing ID 1


class TestUVRepositoryToggleComplete:
    """Test UVRepository toggle_complete operations."""

    def test_toggle_complete_changes_status_in_uv(self, populated_repository):
        """Test toggle_complete operation updates task status in UV."""
        task = populated_repository.get(1)
        original_status = task.completed

        updated_task = populated_repository.toggle_complete(1)

        assert updated_task.completed != original_status

        # Verify updated in UV
        tasks = uv.get('tasks')
        assert tasks[1].completed != original_status

    def test_toggle_complete_nonexistent_task_raises_task_not_found(self, uv_repository):
        """Test toggle_complete raises TaskNotFoundError for invalid ID."""
        with pytest.raises(TaskNotFoundError) as exc_info:
            uv_repository.toggle_complete(999)

        assert exc_info.value.task_id == 999


class TestUVRepositoryGetNextId:
    """Test UVRepository get_next_id operations."""

    def test_get_next_id_returns_1_for_empty_repository(self, uv_repository):
        """Test get_next_id returns 1 for new repository."""
        next_id = uv_repository.get_next_id()

        assert next_id == 1

    def test_get_next_id_increments_after_add(self, uv_repository):
        """Test get_next_id returns incremented value after adds."""
        uv_repository.add(Task.create(title="Task 1"))
        next_id = uv_repository.get_next_id()

        assert next_id == 2


class TestUVRepositoryClear:
    """Test UVRepository clear operations (for testing)."""

    def test_clear_removes_all_tasks(self, populated_repository):
        """Test clear operation removes all tasks from UV."""
        populated_repository.clear()

        tasks = populated_repository.get_all()
        next_id = populated_repository.get_next_id()

        assert tasks == []
        assert next_id == 1
