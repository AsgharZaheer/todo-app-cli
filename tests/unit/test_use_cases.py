"""Unit tests for application use cases.

Tests use cases with mock repository to verify business logic.
"""

import pytest
from unittest.mock import Mock

from src.application.exceptions import TaskNotFoundError, ValidationError
from src.domain.entities import Task


class TestAddTaskUseCase:
    """Test AddTask use case (will be implemented in T017)."""

    def test_add_task_with_valid_inputs_calls_repository_add(self, mock_repository):
        """T014 [US1]: Test AddTask use case with valid inputs."""
        # This test will be implemented when use cases are created in T017
        # For now, this serves as the test specification
        pytest.skip("Use case not yet implemented - will pass after T017")

    def test_add_task_with_empty_title_raises_validation_error(self, mock_repository):
        """Test AddTask use case rejects empty title."""
        pytest.skip("Use case not yet implemented - will pass after T017")

    def test_add_task_returns_task_with_assigned_id(self, mock_repository):
        """Test AddTask use case returns task with ID from repository."""
        pytest.skip("Use case not yet implemented - will pass after T017")


class TestViewTasksUseCase:
    """Test ViewTasks use case (will be implemented in T018)."""

    def test_view_tasks_returns_all_tasks_from_repository(self, mock_repository):
        """T015 [US1]: Test ViewTasks use case returns all tasks."""
        pytest.skip("Use case not yet implemented - will pass after T018")

    def test_view_tasks_returns_empty_list_when_no_tasks(self, mock_repository):
        """Test ViewTasks use case returns empty list when repository is empty."""
        pytest.skip("Use case not yet implemented - will pass after T018")


class TestUpdateTaskUseCase:
    """Test UpdateTask use case (will be implemented in T037)."""

    def test_update_task_with_new_title_calls_repository_update(self, mock_repository):
        """Test UpdateTask use case with new title."""
        pytest.skip("Use case not yet implemented - will pass after T037")

    def test_update_task_with_nonexistent_id_raises_task_not_found(self, mock_repository):
        """Test UpdateTask use case with invalid ID."""
        pytest.skip("Use case not yet implemented - will pass after T037")


class TestMarkCompleteUseCase:
    """Test MarkComplete use case (will be implemented in T044)."""

    def test_mark_complete_toggles_task_status(self, mock_repository):
        """Test MarkComplete use case toggles completion status."""
        pytest.skip("Use case not yet implemented - will pass after T044")

    def test_mark_complete_with_nonexistent_id_raises_task_not_found(self, mock_repository):
        """Test MarkComplete use case with invalid ID."""
        pytest.skip("Use case not yet implemented - will pass after T044")


class TestDeleteTaskUseCase:
    """Test DeleteTask use case (will be implemented in T050)."""

    def test_delete_task_removes_task_from_repository(self, mock_repository):
        """Test DeleteTask use case removes task."""
        pytest.skip("Use case not yet implemented - will pass after T050")

    def test_delete_task_with_nonexistent_id_returns_false(self, mock_repository):
        """Test DeleteTask use case with invalid ID."""
        pytest.skip("Use case not yet implemented - will pass after T050")


class TestCheckDueTasksUseCase:
    """T030-T031 [US2] Unit test for CheckDueTasks use case."""

    def test_categorize_overdue_tasks(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import CheckDueTasks

        past = datetime.now() - timedelta(days=5)
        overdue_task = Task(id=1, title="Overdue", due_date=past, completed=False)
        mock_repository.get_all.return_value = [overdue_task]
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.overdue) == 1
        assert result.overdue[0].id == 1

    def test_categorize_due_today_tasks(self, mock_repository):
        from datetime import datetime
        from src.application.use_cases import CheckDueTasks

        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        today_task = Task(id=1, title="Today", due_date=today, completed=False)
        mock_repository.get_all.return_value = [today_task]
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.due_today) == 1

    def test_categorize_due_tomorrow_tasks(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import CheckDueTasks

        tomorrow = (datetime.now() + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        tomorrow_task = Task(id=1, title="Tomorrow", due_date=tomorrow, completed=False)
        mock_repository.get_all.return_value = [tomorrow_task]
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.due_tomorrow) == 1

    def test_exclude_completed_tasks(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import CheckDueTasks

        past = datetime.now() - timedelta(days=5)
        completed_task = Task(id=1, title="Done", due_date=past, completed=True)
        mock_repository.get_all.return_value = [completed_task]
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.overdue) == 0

    def test_exclude_no_due_date_tasks(self, mock_repository):
        from src.application.use_cases import CheckDueTasks

        no_date_task = Task(id=1, title="No date", completed=False)
        mock_repository.get_all.return_value = [no_date_task]
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.overdue) == 0
        assert len(result.due_today) == 0
        assert len(result.due_tomorrow) == 0

    def test_empty_repository(self, mock_repository):
        from src.application.use_cases import CheckDueTasks

        mock_repository.get_all.return_value = []
        use_case = CheckDueTasks(mock_repository)
        result = use_case.execute()
        assert len(result.overdue) == 0
        assert len(result.due_today) == 0
        assert len(result.due_tomorrow) == 0


class TestHandleRecurrenceUseCase:
    """T045 [US3] Unit test for HandleRecurrence use case."""

    def test_create_next_instance_for_daily_task(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import HandleRecurrence

        due = datetime(2026, 3, 1)
        task = Task(id=1, title="Daily", due_date=due, recurrence_type="daily", completed=True)

        def mock_add(new_task):
            new_task.id = 2
            return new_task
        mock_repository.add.side_effect = mock_add

        use_case = HandleRecurrence(mock_repository)
        new_task = use_case.execute(task)
        assert new_task is not None
        assert new_task.due_date == due + timedelta(days=1)
        assert new_task.recurrence_type == "daily"
        assert new_task.completed is False

    def test_create_next_instance_for_weekly_task(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import HandleRecurrence

        due = datetime(2026, 3, 1)
        task = Task(id=1, title="Weekly", due_date=due, recurrence_type="weekly", completed=True)

        def mock_add(new_task):
            new_task.id = 2
            return new_task
        mock_repository.add.side_effect = mock_add

        use_case = HandleRecurrence(mock_repository)
        new_task = use_case.execute(task)
        assert new_task.due_date == due + timedelta(weeks=1)

    def test_create_next_instance_for_monthly_task(self, mock_repository):
        from datetime import datetime
        from src.application.use_cases import HandleRecurrence

        due = datetime(2026, 3, 15)
        task = Task(id=1, title="Monthly", due_date=due, recurrence_type="monthly", completed=True)

        def mock_add(new_task):
            new_task.id = 2
            return new_task
        mock_repository.add.side_effect = mock_add

        use_case = HandleRecurrence(mock_repository)
        new_task = use_case.execute(task)
        assert new_task.due_date == datetime(2026, 4, 15)

    def test_non_recurring_task_returns_none(self, mock_repository):
        from src.application.use_cases import HandleRecurrence

        task = Task(id=1, title="Once", completed=True)
        use_case = HandleRecurrence(mock_repository)
        result = use_case.execute(task)
        assert result is None

    def test_preserves_metadata(self, mock_repository):
        from datetime import datetime, timedelta
        from src.application.use_cases import HandleRecurrence
        from src.domain.entities import Priority

        due = datetime(2026, 3, 1)
        task = Task(id=1, title="Report", description="Monthly report",
                    due_date=due, recurrence_type="daily",
                    priority=Priority.HIGH, tags=["work", "monthly"], completed=True)

        def mock_add(new_task):
            new_task.id = 2
            return new_task
        mock_repository.add.side_effect = mock_add

        use_case = HandleRecurrence(mock_repository)
        new_task = use_case.execute(task)
        assert new_task.title == "Report"
        assert new_task.description == "Monthly report"
        assert new_task.priority == Priority.HIGH
        assert "work" in new_task.tags
        assert "monthly" in new_task.tags
