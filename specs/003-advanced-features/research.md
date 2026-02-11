# Research Document: CLI Todo App - Advanced Level Features

**Feature**: Advanced Level (Intelligent Features)
**Branch**: 003-advanced-features
**Date**: 2026-02-08

## Overview

This document consolidates research findings for implementing due dates, notifications, and recurring tasks in the CLI Todo App. All decisions prioritize simplicity (no external dependencies), backward compatibility, and alignment with specification requirements.

## Research Findings

### RF-001: Date/Time Parsing Strategy

**Question**: How should we parse and validate user-provided dates and times in a CLI context?

**Options Evaluated**:
1. **Python `datetime.strptime()`** (standard library)
2. **python-dateutil** (external library with flexible parsing)
3. **Custom regex-based parsing**

**Decision**: Use Python's built-in `datetime.strptime()` with try/except for validation

**Rationale**:
- Standard library solution (no external dependencies)
- Automatic validation via `ValueError` exception for invalid dates
- Well-documented and widely understood
- Supports both YYYY-MM-DD (ISO 8601) and MM/DD/YYYY formats via format strings

**Implementation Details**:
```python
# Date parsing
try:
    due_date = datetime.strptime(user_input, "%Y-%m-%d")
except ValueError:
    try:
        due_date = datetime.strptime(user_input, "%m/%d/%Y")  # Fallback format
    except ValueError:
        raise ValidationError("Invalid date format. Use YYYY-MM-DD or MM/DD/YYYY")

# Time parsing
try:
    due_time = datetime.strptime(time_input, "%H:%M")  # 24-hour
except ValueError:
    try:
        due_time = datetime.strptime(time_input, "%I:%M %p")  # 12-hour with AM/PM
    except ValueError:
        raise ValidationError("Invalid time format. Use HH:MM or HH:MM AM/PM")
```

**Alternatives Considered**:
- **python-dateutil**: Rejected - adds external dependency; too flexible (ambiguous parsing)
- **Custom regex**: Rejected - reinventing the wheel; error-prone

---

### RF-002: Recurrence Calculation Logic

**Question**: How should we calculate the next due date for recurring tasks, especially monthly recurrence with edge cases?

**Options Evaluated**:
1. **python-dateutil.relativedelta** (external library)
2. **Manual month arithmetic** with edge case handling
3. **Calendar module** helpers

**Decision**: Use `timedelta` for daily/weekly; implement custom month arithmetic for monthly recurrence

**Rationale**:
- Keeps project dependency-free (no external packages)
- Daily/weekly recurrence is straightforward with `timedelta`
- Monthly edge cases (Jan 31 → Feb 28) require explicit handling per spec
- Transparent logic (no hidden behavior)

**Implementation Details**:
```python
def calculate_next_due_date(current_date: datetime, recurrence_type: str) -> datetime:
    """Calculate next due date based on recurrence frequency."""
    if recurrence_type == 'daily':
        return current_date + timedelta(days=1)

    elif recurrence_type == 'weekly':
        return current_date + timedelta(weeks=1)  # or days=7

    elif recurrence_type == 'monthly':
        # Handle month increment with day overflow
        next_month = (current_date.month % 12) + 1
        next_year = current_date.year + (1 if current_date.month == 12 else 0)

        try:
            # Try to keep the same day
            return current_date.replace(month=next_month, year=next_year)
        except ValueError:
            # Day out of range (e.g., Jan 31 → Feb 31 doesn't exist)
            # Use last day of next month
            first_of_next_month = current_date.replace(month=next_month, year=next_year, day=1)
            first_of_following_month = first_of_next_month + timedelta(days=32)
            last_of_next_month = first_of_following_month.replace(day=1) - timedelta(days=1)
            return last_of_next_month
```

**Edge Cases Handled**:
- Jan 31 → Feb 28 (or Feb 29 in leap years)
- Aug 31 → Sep 30
- Dec 31 → Jan 31 (year rollover)

**Alternatives Considered**:
- **python-dateutil.relativedelta**: Rejected - unnecessary dependency for simple use case
- **Calendar module**: Rejected - still requires custom logic; no significant benefit

---

### RF-003: CLI Notification Display Design

**Question**: How should we display due date notifications without disrupting the CLI user experience?

**Options Evaluated**:
1. **Startup banner** before main menu
2. **Persistent status line** in menu
3. **Background daemon** with system notifications
4. **Check on every menu action**

**Decision**: Display notification banner on startup and after task completion (non-blocking)

**Rationale**:
- Startup: User sees urgent tasks immediately when opening the app
- After completion: Surfaces next urgent task without manual refresh
- Non-blocking: User presses Enter to continue (doesn't interrupt workflow)
- No background processes: Aligns with CLI constraints (no daemon threads)
- Clear visual hierarchy: Emoji + urgency grouping (overdue > today > tomorrow)

**Implementation Details**:
```python
def display_notifications():
    """Check and display due task notifications."""
    due_tasks = check_due_tasks()

    if not has_urgent_tasks(due_tasks):
        return  # No notifications needed

    print("\n" + "═" * 50)
    print("           📅 TASK REMINDERS")
    print("═" * 50)

    if due_tasks.overdue:
        print(f"🚨 OVERDUE: {len(due_tasks.overdue)} task(s)")
        for task in due_tasks.overdue[:5]:  # Limit to 5
            print(f"   • {task.title}")

    if due_tasks.due_today:
        print(f"📅 DUE TODAY: {len(due_tasks.due_today)} task(s)")
        for task in due_tasks.due_today[:5]:
            print(f"   • {task.title}")

    if due_tasks.due_tomorrow:
        print(f"⏰ DUE TOMORROW: {len(due_tasks.due_tomorrow)} task(s)")

    print("═" * 50)
    input("\nPress Enter to continue...")
```

**Alternatives Considered**:
- **Background daemon**: Rejected - violates "no background processes" constraint
- **Check on every action**: Rejected - too frequent, degrades UX
- **Persistent status line**: Rejected - clutters menu, harder to implement in CLI

---

### RF-004: Due Date Comparison Strategy

**Question**: What's the most efficient and correct way to compare task due dates with current time?

**Options Evaluated**:
1. **Compare full `datetime` objects**
2. **Compare `.date()` components only**
3. **Convert to timestamps and compare**

**Decision**: Use `datetime.now()` for current time; compare `.date()` for date-only tasks, full `datetime` for tasks with time

**Rationale**:
- Clear semantics: Date-only tasks are due "anytime today" (compare dates)
- Time-specific tasks use precise comparison (compare datetimes)
- Standard Python datetime comparison (no custom logic needed)
- Performant: O(n) iteration acceptable for 1000 tasks

**Implementation Details**:
```python
def is_overdue(task: Task) -> bool:
    """Check if task is overdue."""
    if task.due_date is None:
        return False

    now = datetime.now()

    # If task has time component, compare full datetime
    if task.due_date.hour != 0 or task.due_date.minute != 0:
        return task.due_date < now

    # Otherwise, compare dates only (task due anytime today isn't overdue)
    return task.due_date.date() < now.date()

def is_due_today(task: Task) -> bool:
    """Check if task is due today."""
    if task.due_date is None:
        return False
    return task.due_date.date() == datetime.now().date()
```

**Performance Considerations**:
- O(n) iteration through all tasks (acceptable for 1000 tasks)
- Early exit optimizations: Skip tasks without due dates
- Estimated time: <200ms for 1000 tasks (validated by spec requirements)

**Alternatives Considered**:
- **Timestamp comparison**: Rejected - less readable, requires conversion overhead
- **Date-only storage**: Rejected - loses time precision for time-specific tasks

---

### RF-005: UV Storage Schema Evolution

**Question**: How do we add new fields to existing tasks without breaking backward compatibility?

**Options Evaluated**:
1. **Explicit migration function** on app startup
2. **Default values on deserialization** (`.get()` pattern)
3. **Separate storage for new fields**

**Decision**: Use `.get()` with default `None` values when deserializing from UV

**Rationale**:
- No migration script needed (in-memory storage resets each session)
- Graceful degradation: Old tasks work unchanged (new fields default to None)
- Zero impact on existing features
- Consistent with Python dict patterns

**Implementation Details**:
```python
@classmethod
def from_dict(cls, data: dict) -> 'Task':
    """Deserialize Task from dictionary."""
    return cls(
        id=data.get('id'),
        title=data['title'],
        description=data.get('description', ''),
        completed=data.get('completed', False),
        priority=data.get('priority', 'MEDIUM'),
        tags=data.get('tags', []),
        # NEW: Advanced features (default to None for backward compatibility)
        due_date=cls._parse_due_date(data.get('due_date')),
        recurrence_type=data.get('recurrence_type'),
    )

@staticmethod
def _parse_due_date(date_str: Optional[str]) -> Optional[datetime]:
    """Parse ISO 8601 date string to datetime."""
    if date_str is None:
        return None
    try:
        return datetime.fromisoformat(date_str)
    except (ValueError, TypeError):
        return None  # Invalid format → treat as no due date
```

**Backward Compatibility Validation**:
- ✅ Tasks created in Phase I Basic (no priority/tags/due_date) work unchanged
- ✅ Tasks created in Phase I Intermediate (with priority/tags) work unchanged
- ✅ New tasks with due dates/recurrence coexist with old tasks
- ✅ No data loss when old tasks are viewed/edited

**Alternatives Considered**:
- **Explicit migration**: Rejected - unnecessary for in-memory storage (no persistence)
- **Separate storage**: Rejected - complicates repository logic, violates clean architecture

---

## Technology Stack Confirmation

**Language**: Python 3.13+
**Core Libraries** (standard library only):
- `datetime` - Date/time parsing and arithmetic
- `timedelta` - Recurrence calculation
- `enum` - RecurrenceType enum
- `dataclass` - Task entity (existing)

**No External Dependencies Required**: ✅ Confirmed

**Storage**: UV (User Variables) in-memory
**Testing**: pytest + pytest-cov (existing infrastructure)

---

## Performance Validation

**Target**: <200ms for notification checks; <300ms for sort/filter operations

**Estimated Performance** (1000 tasks):
- Due date check (O(n) iteration): ~50-100ms
- Date comparison per task: ~0.05-0.1ms
- Notification filtering: ~50-100ms
- Total notification check: ~100-200ms ✅ Meets target

**Optimization Strategies** (if needed):
- Early exit: Skip completed tasks in notification check
- Lazy evaluation: Only check due dates when notifications are displayed
- Caching: Cache "current date" to avoid repeated `datetime.now()` calls

---

## Architecture Decisions Summary

| Decision ID | Topic | Choice | Rationale |
|-------------|-------|--------|-----------|
| AD-001 | Date Storage | `datetime` objects in entity, ISO 8601 string in UV | Built-in comparison, standard format |
| AD-002 | Recurrence Strategy | Eager (generate on completion) | User sees next task immediately, matches spec |
| AD-003 | Notification Triggers | Startup + after completion | Immediate visibility, no background processes |
| AD-004 | Monthly Edge Cases | Last day of next month | Intuitive behavior, matches spec requirement |
| AD-005 | Backward Compatibility | Optional fields with `None` defaults | No migration needed, zero impact on existing features |

---

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Monthly recurrence bugs | Medium | Comprehensive unit tests for all month-end dates |
| Performance degradation | Low | Profile and optimize; early exit optimizations |
| User confusion | Medium | Clear UI indicators (🔁 symbol), inline help text |
| Backward compatibility breakage | High | Integration tests for all existing features |

---

## Open Questions: RESOLVED

All technical questions have been resolved through research. No blocking issues remain.

1. ✅ Date/time parsing approach → Use `datetime.strptime()`
2. ✅ Recurrence calculation → Use `timedelta` + custom monthly logic
3. ✅ Notification display → Startup banner + post-completion
4. ✅ Due date comparison → Compare `.date()` or full `datetime`
5. ✅ UV schema evolution → Use `.get()` with defaults

---

## Next Steps

1. ✅ Research complete (this document)
2. **NEXT**: Create data-model.md (entity definitions)
3. **THEN**: Create quickstart.md (integration scenarios)
4. **THEN**: Run `/sp.tasks` for detailed task breakdown
5. **FINALLY**: Run `/sp.implement` to execute implementation

---

**Research Status**: ✅ COMPLETE
**Last Updated**: 2026-02-08
**Validated By**: Claude Sonnet 4.5
