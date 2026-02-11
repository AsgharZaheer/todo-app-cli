"""Unit tests for domain entities.

Tests Task entity creation, validation, and business logic.
"""

import pytest
from datetime import datetime, timezone, timedelta

from src.domain.entities import Task, Priority


class TestTaskCreation:
    """Test Task entity creation and initialization."""

    def test_create_task_with_valid_title_and_description(self):
        """T012 [US1]: Test Task creation with valid title and description."""
        task = Task.create(title="Buy groceries", description="Milk, eggs, bread")

        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.completed is False
        assert task.id is None  # ID assigned by repository
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_create_task_with_only_title(self):
        """Test Task creation with only title (description optional)."""
        task = Task.create(title="Call dentist")

        assert task.title == "Call dentist"
        assert task.description == ""
        assert task.completed is False

    def test_create_task_strips_whitespace_from_title(self):
        """Test that task title is stripped of leading/trailing whitespace."""
        task = Task.create(title="  Spaced Title  ")

        assert task.title == "Spaced Title"

    def test_task_has_timestamps_on_creation(self):
        """Test that created_at and updated_at are set on creation."""
        before = datetime.now(timezone.utc)
        task = Task.create(title="Test Task")
        after = datetime.now(timezone.utc)

        assert before <= task.created_at <= after
        assert before <= task.updated_at <= after
        assert task.created_at == task.updated_at  # Same on creation


class TestTaskValidation:
    """Test Task entity validation rules."""

    def test_empty_title_raises_value_error(self):
        """T013 [US1]: Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task.create(title="")

    def test_whitespace_only_title_raises_value_error(self):
        """Test that whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task.create(title="   ")

    def test_title_too_long_raises_value_error(self):
        """T013 [US1]: Test that title exceeding 200 characters raises ValueError."""
        long_title = "x" * 201

        with pytest.raises(ValueError, match="Title must be between 1 and 200 characters"):
            Task.create(title=long_title)

    def test_title_exactly_200_chars_is_valid(self):
        """Test that title with exactly 200 characters is valid."""
        title_200_chars = "x" * 200
        task = Task.create(title=title_200_chars)

        assert len(task.title) == 200

    def test_description_too_long_raises_value_error(self):
        """T013 [US1]: Test that description exceeding 2000 characters raises ValueError."""
        long_description = "x" * 2001

        with pytest.raises(ValueError, match="Description cannot exceed 2000 characters"):
            Task.create(title="Valid Title", description=long_description)

    def test_description_exactly_2000_chars_is_valid(self):
        """Test that description with exactly 2000 characters is valid."""
        description_2000_chars = "x" * 2000
        task = Task.create(title="Valid Title", description=description_2000_chars)

        assert len(task.description) == 2000


class TestTaskUpdateMethods:
    """Test Task entity update methods."""

    def test_update_title_changes_title_and_refreshes_timestamp(self):
        """Test that update_title changes title and updates updated_at."""
        task = Task.create(title="Original Title")
        original_updated_at = task.updated_at

        # Small delay to ensure timestamp difference
        task.update_title("Updated Title")

        assert task.title == "Updated Title"
        assert task.updated_at >= original_updated_at

    def test_update_title_with_invalid_title_raises_error(self):
        """Test that update_title with invalid title raises ValueError."""
        task = Task.create(title="Original Title")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            task.update_title("")

    def test_update_description_changes_description_and_refreshes_timestamp(self):
        """Test that update_description changes description and updates updated_at."""
        task = Task.create(title="Task", description="Original")
        original_updated_at = task.updated_at

        task.update_description("Updated description")

        assert task.description == "Updated description"
        assert task.updated_at >= original_updated_at

    def test_update_description_with_invalid_description_raises_error(self):
        """Test that update_description with too long description raises ValueError."""
        task = Task.create(title="Task")
        long_description = "x" * 2001

        with pytest.raises(ValueError, match="Description cannot exceed 2000 characters"):
            task.update_description(long_description)


class TestTaskToggleComplete:
    """Test Task completion status toggling."""

    def test_toggle_complete_changes_status_from_false_to_true(self):
        """Test that toggle_complete changes status from incomplete to complete."""
        task = Task.create(title="Task")
        assert task.completed is False

        task.toggle_complete()

        assert task.completed is True

    def test_toggle_complete_changes_status_from_true_to_false(self):
        """Test that toggle_complete changes status from complete to incomplete."""
        task = Task(title="Task", completed=True)
        assert task.completed is True

        task.toggle_complete()

        assert task.completed is False

    def test_toggle_complete_refreshes_updated_at(self):
        """Test that toggle_complete updates updated_at timestamp."""
        task = Task.create(title="Task")
        original_updated_at = task.updated_at

        task.toggle_complete()

        assert task.updated_at >= original_updated_at


class TestTaskSerialization:
    """Test Task serialization methods."""

    def test_to_dict_returns_all_fields(self):
        """Test that to_dict returns dictionary with all task fields."""
        task = Task(
            id=1,
            title="Test Task",
            description="Test description",
            completed=False,
            created_at=datetime(2026, 2, 8, 10, 0, 0, tzinfo=timezone.utc),
            updated_at=datetime(2026, 2, 8, 11, 0, 0, tzinfo=timezone.utc)
        )

        result = task.to_dict()

        assert result["id"] == 1
        assert result["title"] == "Test Task"
        assert result["description"] == "Test description"
        assert result["completed"] is False
        assert result["created_at"] == "2026-02-08T10:00:00+00:00"
        assert result["updated_at"] == "2026-02-08T11:00:00+00:00"


class TestTaskEquality:
    """Test Task equality and hashing."""

    def test_tasks_with_same_id_are_equal(self):
        """Test that tasks with the same ID are considered equal."""
        task1 = Task(id=1, title="Task 1")
        task2 = Task(id=1, title="Task 2")

        assert task1 == task2

    def test_tasks_with_different_ids_are_not_equal(self):
        """Test that tasks with different IDs are not equal."""
        task1 = Task(id=1, title="Task")
        task2 = Task(id=2, title="Task")

        assert task1 != task2

    def test_task_repr_includes_key_information(self):
        """Test that __repr__ includes ID, title, and status."""
        task = Task(id=1, title="Test Task", completed=True)

        repr_str = repr(task)

        assert "id=1" in repr_str
        assert "Test Task" in repr_str
        assert "✓" in repr_str


class TestPriorityEnum:
    """T011 [US1]: Test Priority enum validation."""

    def test_priority_enum_has_high_medium_low_values(self):
        """Test that Priority enum has HIGH, MEDIUM, LOW values."""
        assert Priority.HIGH.value == "high"
        assert Priority.MEDIUM.value == "medium"
        assert Priority.LOW.value == "low"

    def test_priority_enum_string_conversion(self):
        """Test that Priority enum converts to string correctly."""
        assert str(Priority.HIGH.value) == "high"
        assert str(Priority.MEDIUM.value) == "medium"
        assert str(Priority.LOW.value) == "low"

    def test_priority_enum_from_string(self):
        """Test that Priority enum can be created from string."""
        assert Priority["HIGH"] == Priority.HIGH
        assert Priority["MEDIUM"] == Priority.MEDIUM
        assert Priority["LOW"] == Priority.LOW

    def test_invalid_priority_string_raises_key_error(self):
        """Test that invalid priority string raises KeyError."""
        with pytest.raises(KeyError):
            Priority["INVALID"]


class TestTaskPriorityCreation:
    """T012 [US1]: Test Task creation with priority."""

    def test_create_task_with_default_priority(self):
        """Test that task defaults to MEDIUM priority when not specified."""
        task = Task.create(title="Default Priority Task")

        assert task.priority == Priority.MEDIUM

    def test_create_task_with_explicit_high_priority(self):
        """Test task creation with explicit HIGH priority."""
        task = Task.create(title="High Priority Task", priority=Priority.HIGH)

        assert task.priority == Priority.HIGH

    def test_create_task_with_explicit_low_priority(self):
        """Test task creation with explicit LOW priority."""
        task = Task.create(title="Low Priority Task", priority=Priority.LOW)

        assert task.priority == Priority.LOW

    def test_create_task_with_priority_string_high(self):
        """Test task creation with priority as string 'high'."""
        task = Task.create(title="Task", priority="HIGH")

        assert task.priority == Priority.HIGH

    def test_create_task_with_priority_string_medium(self):
        """Test task creation with priority as string 'medium'."""
        task = Task.create(title="Task", priority="MEDIUM")

        assert task.priority == Priority.MEDIUM

    def test_create_task_with_priority_string_low(self):
        """Test task creation with priority as string 'low'."""
        task = Task.create(title="Task", priority="LOW")

        assert task.priority == Priority.LOW


class TestTaskUpdatePriority:
    """T013 [US1]: Test Task.update_priority() method."""

    def test_update_priority_from_medium_to_high(self):
        """Test updating priority from MEDIUM to HIGH."""
        task = Task.create(title="Task")
        assert task.priority == Priority.MEDIUM

        task.update_priority(Priority.HIGH)

        assert task.priority == Priority.HIGH

    def test_update_priority_from_high_to_low(self):
        """Test updating priority from HIGH to LOW."""
        task = Task.create(title="Task", priority=Priority.HIGH)

        task.update_priority(Priority.LOW)

        assert task.priority == Priority.LOW

    def test_update_priority_with_string_value(self):
        """Test updating priority with string value."""
        task = Task.create(title="Task")

        task.update_priority("HIGH")

        assert task.priority == Priority.HIGH

    def test_update_priority_refreshes_timestamp(self):
        """Test that update_priority updates updated_at timestamp."""
        task = Task.create(title="Task")
        original_updated_at = task.updated_at

        task.update_priority(Priority.HIGH)

        assert task.updated_at >= original_updated_at

    def test_update_priority_with_invalid_priority_raises_error(self):
        """Test that update_priority with invalid priority raises ValueError."""
        task = Task.create(title="Task")

        with pytest.raises((ValueError, KeyError)):
            task.update_priority("INVALID")


class TestPriorityValidation:
    """T014 [US1]: Test priority validation (_validate_priority)."""

    def test_validate_priority_accepts_priority_enum(self):
        """Test that _validate_priority accepts Priority enum values."""
        # Should not raise any exception
        Task._validate_priority(Priority.HIGH)
        Task._validate_priority(Priority.MEDIUM)
        Task._validate_priority(Priority.LOW)

    def test_validate_priority_accepts_valid_strings(self):
        """Test that _validate_priority accepts valid string values."""
        # Should not raise any exception
        Task._validate_priority("HIGH")
        Task._validate_priority("MEDIUM")
        Task._validate_priority("LOW")

    def test_to_dict_includes_priority_field(self):
        """Test that to_dict includes priority as string."""
        task = Task(
            id=1,
            title="Test Task",
            priority=Priority.HIGH
        )

        result = task.to_dict()

        assert "priority" in result
        assert result["priority"] == "high"


class TestTaskTagsCreation:
    """T022 [US2]: Test Task creation with tags."""

    def test_create_task_with_single_tag(self):
        """Test task creation with a single tag."""
        task = Task.create(title="Task", tags=["work"])

        assert task.tags == ["work"]

    def test_create_task_with_multiple_tags(self):
        """Test task creation with multiple tags."""
        task = Task.create(title="Task", tags=["work", "urgent", "client"])

        assert len(task.tags) == 3
        assert "work" in task.tags
        assert "urgent" in task.tags
        assert "client" in task.tags

    def test_create_task_with_empty_tags(self):
        """Test task creation with empty tags list."""
        task = Task.create(title="Task", tags=[])

        assert task.tags == []

    def test_create_task_with_no_tags_parameter(self):
        """Test task creation without tags parameter defaults to empty list."""
        task = Task.create(title="Task")

        assert task.tags == []


class TestTagNormalization:
    """T023 [US2]: Test tag normalization."""

    def test_tags_normalized_to_lowercase(self):
        """Test that tags are normalized to lowercase."""
        task = Task.create(title="Task", tags=["Work", "URGENT", "Client"])

        assert "work" in task.tags
        assert "urgent" in task.tags
        assert "client" in task.tags
        assert "Work" not in task.tags
        assert "URGENT" not in task.tags

    def test_tags_deduplicated_case_insensitive(self):
        """Test that duplicate tags (case-insensitive) are removed."""
        task = Task.create(title="Task", tags=["work", "WORK", "Work", "urgent"])

        assert task.tags.count("work") == 1
        assert len(task.tags) == 2
        assert "work" in task.tags
        assert "urgent" in task.tags

    def test_tags_sorted_alphabetically(self):
        """Test that tags are sorted alphabetically."""
        task = Task.create(title="Task", tags=["zebra", "apple", "monkey"])

        assert task.tags == ["apple", "monkey", "zebra"]

    def test_whitespace_stripped_from_tags(self):
        """Test that whitespace is stripped from tags."""
        task = Task.create(title="Task", tags=["  work  ", " urgent ", "client"])

        assert "work" in task.tags
        assert "urgent" in task.tags
        assert "  work  " not in task.tags


class TestTagValidation:
    """T024 [US2]: Test tag validation."""

    def test_tag_count_limit_enforced(self):
        """Test that maximum 10 tags per task is enforced."""
        eleven_tags = [f"tag{i}" for i in range(11)]

        with pytest.raises(ValueError, match="Maximum 10 tags"):
            Task.create(title="Task", tags=eleven_tags)

    def test_exactly_10_tags_is_valid(self):
        """Test that exactly 10 tags is allowed."""
        ten_tags = [f"tag{i}" for i in range(10)]
        task = Task.create(title="Task", tags=ten_tags)

        assert len(task.tags) == 10

    def test_tag_length_limit_enforced(self):
        """Test that tags exceeding 20 characters are rejected."""
        long_tag = "a" * 21

        with pytest.raises(ValueError, match="exceeds 20 characters"):
            Task.create(title="Task", tags=[long_tag])

    def test_tag_exactly_20_chars_is_valid(self):
        """Test that tag with exactly 20 characters is allowed."""
        tag_20_chars = "a" * 20
        task = Task.create(title="Task", tags=[tag_20_chars])

        assert tag_20_chars in task.tags

    def test_empty_tag_strings_ignored(self):
        """Test that empty strings in tags list are ignored."""
        task = Task.create(title="Task", tags=["work", "", "  ", "urgent"])

        assert "" not in task.tags
        assert len(task.tags) == 2
        assert "work" in task.tags
        assert "urgent" in task.tags


class TestTaskTagUpdateMethods:
    """T025 [US2]: Test Task.update_tags(), add_tag(), remove_tag() methods."""

    def test_update_tags_replaces_all_tags(self):
        """Test that update_tags replaces all existing tags."""
        task = Task.create(title="Task", tags=["old1", "old2"])
        original_updated_at = task.updated_at

        task.update_tags(["new1", "new2", "new3"])

        assert task.tags == ["new1", "new2", "new3"]
        assert task.updated_at >= original_updated_at

    def test_add_tag_adds_single_tag(self):
        """Test that add_tag adds a single tag."""
        task = Task.create(title="Task", tags=["work"])

        task.add_tag("urgent")

        assert "urgent" in task.tags
        assert len(task.tags) == 2

    def test_add_tag_prevents_duplicates(self):
        """Test that add_tag doesn't add duplicate tags."""
        task = Task.create(title="Task", tags=["work"])

        task.add_tag("work")  # Try to add duplicate

        assert task.tags.count("work") == 1
        assert len(task.tags) == 1

    def test_add_tag_enforces_count_limit(self):
        """Test that add_tag enforces 10 tag limit."""
        ten_tags = [f"tag{i}" for i in range(10)]
        task = Task.create(title="Task", tags=ten_tags)

        with pytest.raises(ValueError, match="Maximum 10 tags"):
            task.add_tag("another")

    def test_add_tag_enforces_length_limit(self):
        """Test that add_tag enforces 20 character limit."""
        task = Task.create(title="Task", tags=[])
        long_tag = "a" * 21

        with pytest.raises(ValueError, match="exceeds 20 characters"):
            task.add_tag(long_tag)

    def test_remove_tag_removes_existing_tag(self):
        """Test that remove_tag removes an existing tag."""
        task = Task.create(title="Task", tags=["work", "urgent", "client"])

        task.remove_tag("urgent")

        assert "urgent" not in task.tags
        assert len(task.tags) == 2
        assert "work" in task.tags
        assert "client" in task.tags

    def test_remove_tag_case_insensitive(self):
        """Test that remove_tag is case-insensitive."""
        task = Task.create(title="Task", tags=["work", "urgent"])

        task.remove_tag("URGENT")

        assert "urgent" not in task.tags
        assert len(task.tags) == 1

    def test_remove_nonexistent_tag_does_nothing(self):
        """Test that removing non-existent tag doesn't raise error."""
        task = Task.create(title="Task", tags=["work"])

        task.remove_tag("nonexistent")  # Should not raise

        assert task.tags == ["work"]

    def test_to_dict_includes_tags_field(self):
        """Test that to_dict includes tags as list."""
        task = Task(
            id=1,
            title="Test Task",
            tags=["work", "urgent"]
        )

        result = task.to_dict()

        assert "tags" in result
        # Tags are sorted, so they should be in alphabetical order
        assert result["tags"] == ["urgent", "work"]


class TestDueDateParsing:
    """T013 [US1] Unit test for due date parsing."""

    def test_task_creation_with_valid_date(self):
        due = datetime(2026, 3, 15, 0, 0, 0)
        task = Task.create(title="Test", due_date=due)
        assert task.due_date == due

    def test_task_creation_with_date_and_time(self):
        due = datetime(2026, 3, 15, 14, 30, 0)
        task = Task.create(title="Test", due_date=due)
        assert task.due_date == due
        assert task.due_date.hour == 14
        assert task.due_date.minute == 30

    def test_task_creation_without_due_date(self):
        task = Task.create(title="Test")
        assert task.due_date is None

    def test_invalid_due_date_type_raises_error(self):
        with pytest.raises(ValueError, match="due_date must be a datetime"):
            Task.create(title="Test", due_date="2026-03-15")


class TestTaskCreationWithDueDate:
    """T014 [US1] Unit test for Task creation with due_date."""

    def test_create_task_with_date_only(self):
        due = datetime(2026, 6, 1)
        task = Task.create(title="Report", due_date=due)
        assert task.due_date == due

    def test_create_task_with_date_and_time(self):
        due = datetime(2026, 6, 1, 17, 0, 0)
        task = Task.create(title="Meeting", due_date=due)
        assert task.due_date.hour == 17

    def test_create_task_without_due_date(self):
        task = Task.create(title="Flexible")
        assert task.due_date is None

    def test_to_dict_includes_due_date(self):
        due = datetime(2026, 3, 15, 14, 30)
        task = Task(id=1, title="Test", due_date=due)
        result = task.to_dict()
        assert result["due_date"] == due.isoformat()

    def test_to_dict_none_due_date(self):
        task = Task(id=1, title="Test")
        result = task.to_dict()
        assert result["due_date"] is None

    def test_to_dict_includes_recurrence_type(self):
        due = datetime(2026, 3, 15)
        task = Task(id=1, title="Test", due_date=due, recurrence_type="daily")
        result = task.to_dict()
        assert result["recurrence_type"] == "daily"

    def test_from_dict_with_due_date(self):
        data = {"id": 1, "title": "Test", "due_date": "2026-03-15T14:30:00", "recurrence_type": None}
        task = Task.from_dict(data)
        assert task.due_date == datetime(2026, 3, 15, 14, 30)

    def test_from_dict_without_due_date(self):
        data = {"id": 1, "title": "Test"}
        task = Task.from_dict(data)
        assert task.due_date is None

    def test_from_dict_backward_compatibility(self):
        data = {
            "id": 1, "title": "Old Task", "description": "Phase I task",
            "completed": False, "priority": "medium", "tags": ["work"],
            "created_at": "2026-02-08T10:00:00+00:00",
            "updated_at": "2026-02-08T10:00:00+00:00",
        }
        task = Task.from_dict(data)
        assert task.due_date is None
        assert task.recurrence_type is None
        assert task.title == "Old Task"
        assert task.priority == Priority.MEDIUM


class TestIsOverdue:
    """T015 [US1] Unit test for is_overdue() method."""

    def test_past_due_date_is_overdue(self):
        past = datetime(2020, 1, 1)
        task = Task(id=1, title="Old", due_date=past)
        assert task.is_overdue() is True

    def test_future_due_date_is_not_overdue(self):
        future = datetime(2030, 12, 31)
        task = Task(id=1, title="Future", due_date=future)
        assert task.is_overdue() is False

    def test_no_due_date_is_not_overdue(self):
        task = Task(id=1, title="No date")
        assert task.is_overdue() is False

    def test_completed_task_is_not_overdue(self):
        past = datetime(2020, 1, 1)
        task = Task(id=1, title="Done", due_date=past, completed=True)
        assert task.is_overdue() is False

    def test_today_date_only_is_not_overdue(self):
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task(id=1, title="Today", due_date=today)
        assert task.is_overdue() is False


class TestIsDueTodayAndTomorrow:
    """T016 [US1] Unit test for is_due_today() and is_due_tomorrow() methods."""

    def test_due_today_returns_true_for_today(self):
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task(id=1, title="Today", due_date=today)
        assert task.is_due_today() is True

    def test_due_today_returns_false_for_tomorrow(self):
        tomorrow = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
        task = Task(id=1, title="Tomorrow", due_date=tomorrow)
        assert task.is_due_today() is False

    def test_due_today_returns_false_for_no_date(self):
        task = Task(id=1, title="No date")
        assert task.is_due_today() is False

    def test_due_today_returns_false_for_completed(self):
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task(id=1, title="Done", due_date=today, completed=True)
        assert task.is_due_today() is False

    def test_due_tomorrow_returns_true_for_tomorrow(self):
        tomorrow = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
        task = Task(id=1, title="Tomorrow", due_date=tomorrow)
        assert task.is_due_tomorrow() is True

    def test_due_tomorrow_returns_false_for_today(self):
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        task = Task(id=1, title="Today", due_date=today)
        assert task.is_due_tomorrow() is False

    def test_due_tomorrow_returns_false_for_no_date(self):
        task = Task(id=1, title="No date")
        assert task.is_due_tomorrow() is False


class TestUpdateDueDate:
    """T017 [US1] Unit test for update_due_date() method."""

    def test_add_due_date_to_task(self):
        task = Task.create(title="Task")
        due = datetime(2026, 6, 15)
        task.update_due_date(due)
        assert task.due_date == due

    def test_update_existing_due_date(self):
        old_due = datetime(2026, 3, 1)
        task = Task.create(title="Task", due_date=old_due)
        new_due = datetime(2026, 6, 15)
        task.update_due_date(new_due)
        assert task.due_date == new_due

    def test_remove_due_date(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Task", due_date=due)
        task.update_due_date(None)
        assert task.due_date is None

    def test_cannot_remove_due_date_from_recurring_task(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Task", due_date=due, recurrence_type="daily")
        with pytest.raises(ValueError, match="Cannot remove due date from recurring task"):
            task.update_due_date(None)

    def test_update_due_date_refreshes_timestamp(self):
        task = Task.create(title="Task")
        original = task.updated_at
        task.update_due_date(datetime(2026, 6, 15))
        assert task.updated_at >= original


class TestRecurrenceValidation:
    """Recurrence validation tests."""

    def test_recurring_task_requires_due_date(self):
        with pytest.raises(ValueError, match="Recurring tasks must have a due date"):
            Task.create(title="Task", recurrence_type="daily")

    def test_valid_recurrence_types(self):
        due = datetime(2026, 3, 1)
        for recurrence in ["daily", "weekly", "monthly"]:
            task = Task.create(title="Task", due_date=due, recurrence_type=recurrence)
            assert task.recurrence_type == recurrence

    def test_invalid_recurrence_type_raises_error(self):
        due = datetime(2026, 3, 1)
        with pytest.raises(ValueError, match="Invalid recurrence type"):
            Task.create(title="Task", due_date=due, recurrence_type="yearly")

    def test_update_recurrence_validates_type(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Task", due_date=due)
        with pytest.raises(ValueError, match="Invalid recurrence type"):
            task.update_recurrence("yearly")

    def test_update_recurrence_requires_due_date(self):
        task = Task.create(title="Task")
        with pytest.raises(ValueError, match="Cannot set recurrence without a due date"):
            task.update_recurrence("daily")

    def test_update_recurrence_to_none(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Task", due_date=due, recurrence_type="daily")
        task.update_recurrence(None)
        assert task.recurrence_type is None


class TestCalculateNextDueDate:
    """T042-T043 [US3] Unit test for calculate_next_due_date()."""

    def test_daily_recurrence(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Daily", due_date=due, recurrence_type="daily")
        assert task.calculate_next_due_date() == datetime(2026, 3, 2)

    def test_weekly_recurrence(self):
        due = datetime(2026, 3, 1)
        task = Task.create(title="Weekly", due_date=due, recurrence_type="weekly")
        assert task.calculate_next_due_date() == datetime(2026, 3, 8)

    def test_monthly_recurrence(self):
        due = datetime(2026, 3, 15)
        task = Task.create(title="Monthly", due_date=due, recurrence_type="monthly")
        assert task.calculate_next_due_date() == datetime(2026, 4, 15)

    def test_monthly_jan31_to_feb28(self):
        due = datetime(2026, 1, 31)
        task = Task.create(title="Monthly", due_date=due, recurrence_type="monthly")
        result = task.calculate_next_due_date()
        assert result == datetime(2026, 2, 28)

    def test_monthly_aug31_to_sep30(self):
        due = datetime(2026, 8, 31)
        task = Task.create(title="Monthly", due_date=due, recurrence_type="monthly")
        result = task.calculate_next_due_date()
        assert result == datetime(2026, 9, 30)

    def test_monthly_dec31_to_jan31(self):
        due = datetime(2026, 12, 31)
        task = Task.create(title="Monthly", due_date=due, recurrence_type="monthly")
        result = task.calculate_next_due_date()
        assert result == datetime(2027, 1, 31)

    def test_non_recurring_returns_none(self):
        task = Task.create(title="Once")
        assert task.calculate_next_due_date() is None

    def test_recurring_without_due_date_raises(self):
        task = Task.create(title="Test")
        task.recurrence_type = "daily"
        with pytest.raises(ValueError, match="Recurring tasks must have a due date"):
            task.calculate_next_due_date()
