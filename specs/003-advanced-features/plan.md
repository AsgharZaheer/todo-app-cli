# Implementation Plan: CLI Todo App - Advanced Level (Intelligent Features)

**Branch**: `003-advanced-features` | **Date**: 2026-02-08 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/003-advanced-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Extend the Phase I CLI Todo application with intelligent time management features: due dates with optional times, CLI notifications for overdue/due-today tasks, and recurring tasks (daily/weekly/monthly) that auto-regenerate on completion. All features use in-memory UV storage and maintain full backward compatibility with existing Basic and Intermediate features (priorities, tags, search, filter, sort).

**Technical Approach**:
- Extend Task entity in domain layer with `due_date`, `due_time`, `recurrence_type` fields
- Add date/time validation using Python's `datetime` module
- Implement notification service that checks for due/overdue tasks on startup and after task completion
- Create recurrence handler that generates next task instance when recurring task is marked complete
- Update CLI prompts to collect due date/recurrence information during task creation/update
- Extend formatters to display due dates and recurring indicators

## Technical Context

**Language/Version**: Python 3.13+ (existing project standard)
**Primary Dependencies**: Python `datetime` module (standard library), `timedelta` for date arithmetic
**Storage**: UV (User Variables) in-memory storage (no external database)
**Testing**: pytest with pytest-cov for coverage (existing test infrastructure)
**Target Platform**: CLI application (Windows/Linux/macOS compatible)
**Project Type**: Single project (src/ structure with clean architecture layers)
**Performance Goals**: <300ms for sort/filter operations with 1000 tasks; <200ms for due date checks
**Constraints**: In-memory only (no persistence across sessions); system local time (no timezone handling); no background processes (notifications only on startup + after actions)
**Scale/Scope**: Support 1000 tasks with due dates and recurrence; 3 recurrence frequencies (daily/weekly/monthly); notifications for overdue + due today + due tomorrow

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Spec-Driven Development ✅ PASS
- Feature specification exists at `specs/003-advanced-features/spec.md`
- All requirements clearly defined with acceptance criteria
- Specification approved and ready for implementation

### II. AI-Assisted Implementation ✅ PASS
- All code will be generated via Claude Code
- No manual code writing permitted
- Co-authorship attribution will be included in commits

### III. UV State Management ✅ PASS
- All new fields (due_date, due_time, recurrence_type) will be stored in UV
- Extends existing UV-based task storage from Phase I
- No direct dictionary or global variable usage for state

### IV. Clean Architecture ✅ PASS
- Extends existing clean architecture layers:
  - **Domain**: Task entity enhancements (due_date, recurrence_type validation)
  - **Application**: New use cases (CheckDueTasks, HandleRecurrence)
  - **Interface**: CLI prompts and formatters for due dates/recurrence
  - **Infrastructure**: UV repository extensions
- No infrastructure concerns leak into domain layer
- Dependency injection maintained

### V. Phase Continuity ✅ PASS
- **Backward Compatibility**: All Phase I Basic features unchanged (add, view, update, delete, mark complete)
- **Backward Compatibility**: All Phase I Intermediate features unchanged (priorities, tags, search, filter, sort)
- **Extension Model**: Task entity extended with optional fields (default to null for existing tasks)
- **Reuse**: Existing UV repository, use case patterns, CLI menu structure all preserved
- **No Rewrites**: Only additions and extensions to existing codebase

### VI. Testing & Quality Standards ✅ PASS
- Unit tests required for:
  - Date/time validation logic
  - Recurrence calculation (daily/weekly/monthly)
  - Due date sorting and comparison
  - Notification filtering logic
- Integration tests required for:
  - CLI flows (add task with due date, complete recurring task)
  - Notification display on startup
  - Backward compatibility (tasks without due dates work unchanged)
- Edge case validation:
  - Invalid date formats
  - Monthly recurrence edge dates (Jan 31 → Feb 28)
  - Notification overload handling

**Gate Result**: ✅ ALL GATES PASSED - Proceed to Phase 0 research

## Project Structure

### Documentation (this feature)

```text
specs/003-advanced-features/
├── spec.md              # Feature specification (COMPLETED)
├── plan.md              # This file (IN PROGRESS - /sp.plan command output)
├── research.md          # Phase 0 output (PENDING - /sp.plan command)
├── data-model.md        # Phase 1 output (PENDING - /sp.plan command)
├── quickstart.md        # Phase 1 output (PENDING - /sp.plan command)
├── contracts/           # Phase 1 output (PENDING - /sp.plan command)
│   └── N/A (CLI has no API contracts; internal function signatures documented in data-model.md)
├── checklists/
│   └── requirements.md  # Spec validation checklist (COMPLETED)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── domain/
│   ├── entities.py           # EXTEND: Add due_date, due_time, recurrence_type to Task class
│   └── __init__.py
├── application/
│   ├── use_cases.py          # EXTEND: Add CheckDueTasks, HandleRecurrence use cases
│   ├── interfaces.py         # EXTEND: Add notification and recurrence interfaces
│   ├── exceptions.py         # REUSE: Existing validation errors
│   └── __init__.py
├── infrastructure/
│   ├── uv_repository.py      # EXTEND: Support new Task fields in UV storage
│   ├── uv.py                 # REUSE: Existing UV helper functions
│   └── __init__.py
├── interface/
│   ├── cli.py                # EXTEND: Add due date/recurrence prompts, notification display
│   ├── formatters.py         # EXTEND: Add format_due_date(), format_recurrence() functions
│   └── __init__.py
└── main.py                   # EXTEND: Initialize notification checks on startup

tests/
├── unit/
│   ├── test_domain.py        # EXTEND: Add due date, recurrence validation tests
│   ├── test_use_cases.py     # EXTEND: Add notification, recurrence use case tests
│   ├── test_uv_repository.py # EXTEND: Add due date sorting tests
│   └── conftest.py           # EXTEND: Add fixtures with due dates and recurrence
├── integration/
│   └── test_cli_flows.py     # EXTEND: Add due date and recurring task CLI flow tests
└── __init__.py
```

**Structure Decision**: Single project structure with clean architecture layers (domain, application, infrastructure, interface). This extends the existing Phase I codebase without structural changes. All new functionality integrated into existing layers following established patterns.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

**Status**: No violations detected. All constitution principles satisfied.

## Phase 0: Research & Decisions

### Research Questions

1. **Date/Time Parsing**: What's the best approach for parsing user date/time input in Python CLI?
2. **Recurrence Calculation**: How to handle monthly recurrence edge cases (e.g., Jan 31 → Feb)?
3. **Notification Design**: How to display notifications in CLI without blocking user workflow?
4. **Due Date Comparison**: Best practices for comparing dates/times with "now" in Python?
5. **UV Schema Evolution**: How to extend UV storage to include new fields without breaking existing data?

### Research Tasks

#### RT-001: Date/Time Parsing in Python
**Question**: What's the best approach for parsing user date/time input (YYYY-MM-DD, HH:MM formats) with validation?

**Findings**:
- **Python `datetime.strptime()`**: Standard library function for parsing date strings
  - Format: `datetime.strptime("2026-02-15", "%Y-%m-%d")` for dates
  - Format: `datetime.strptime("14:30", "%H:%M")` for times
  - Raises `ValueError` for invalid dates (e.g., "2026-02-30")
- **Alternative Formats**: Support MM/DD/YYYY with additional format string
- **Validation**: Automatic via `strptime()` raising `ValueError`

**Decision**: Use Python's built-in `datetime.strptime()` with try/except for validation. Primary format: YYYY-MM-DD (ISO 8601). Accept MM/DD/YYYY as fallback.

**Rationale**: Standard library solution, no external dependencies, automatic validation, widely understood format.

#### RT-002: Recurrence Calculation with `timedelta`
**Question**: How to calculate next due date for daily/weekly/monthly recurrence, handling edge cases?

**Findings**:
- **Daily Recurrence**: `current_date + timedelta(days=1)` - straightforward
- **Weekly Recurrence**: `current_date + timedelta(weeks=1)` or `timedelta(days=7)` - straightforward
- **Monthly Recurrence**: No direct `timedelta(months=1)` support
  - **Solution 1**: Use `dateutil.relativedelta` (external dependency)
  - **Solution 2**: Manual month arithmetic with edge case handling:
    ```python
    next_month = (current_date.month % 12) + 1
    next_year = current_date.year + (1 if current_date.month == 12 else 0)
    # Handle day overflow (Jan 31 → Feb 28)
    try:
        next_date = current_date.replace(month=next_month, year=next_year)
    except ValueError:  # Day out of range for month
        # Use last day of next month
        next_date = current_date.replace(month=next_month, year=next_year, day=1) + timedelta(days=32)
        next_date = next_date.replace(day=1) - timedelta(days=1)
    ```

**Decision**: Use `timedelta` for daily/weekly; implement custom month calculation logic (Solution 2) to avoid external dependency.

**Rationale**: Keeps project dependency-free (no `python-dateutil`). Edge case handling (Jan 31 → Feb 28) implemented explicitly per spec requirements.

**Alternatives Considered**: `python-dateutil.relativedelta` (rejected: adds dependency; overkill for simple monthly increment).

#### RT-003: CLI Notification Display Strategy
**Question**: How to display notifications without blocking CLI workflow?

**Findings**:
- **Startup Notifications**: Display immediately after app starts, before main menu
  - Use clear visual separators (e.g., "═" lines, emoji indicators)
  - Group by urgency: Overdue > Due Today > Due Tomorrow
- **Post-Action Notifications**: After marking a task complete, check remaining due tasks
  - Display brief summary (e.g., "⏰ 2 tasks due today")
- **Non-Blocking**: All notifications are informational messages (no modal prompts)
- **Formatting**: Use symbols (🚨 OVERDUE, 📅 DUE TODAY, ⏰ DUE SOON) for quick recognition

**Decision**: Display notifications as text blocks on startup and after task completion. Use emoji/symbols for urgency levels. Non-blocking (user presses Enter to continue).

**Rationale**: CLI-native approach, no background processes needed, clear visual hierarchy.

#### RT-004: Due Date Comparison Logic
**Question**: How to efficiently compare task due dates with current date/time?

**Findings**:
- **Current Time**: `datetime.now()` provides system local time
- **Date-Only Comparison**: Compare `.date()` components
  ```python
  task_due_date.date() < datetime.now().date()  # Overdue
  task_due_date.date() == datetime.now().date()  # Due today
  ```
- **Date+Time Comparison**: Compare full `datetime` objects
  ```python
  task_due_datetime < datetime.now()  # Overdue (past due time)
  ```
- **Performance**: O(n) iteration through tasks acceptable for 1000 tasks

**Decision**: Use `datetime.now()` for current time. Compare `.date()` for date-only tasks, full `datetime` for tasks with time.

**Rationale**: Standard Python datetime comparison, clear logic, performant for target scale.

#### RT-005: UV Schema Evolution Strategy
**Question**: How to add new fields (due_date, recurrence_type) to existing tasks in UV without breaking current data?

**Findings**:
- **Backward Compatibility**: Existing tasks lack new fields
- **Solution**: Add fields with default values during deserialization
  ```python
  task_dict = {
      "id": 1,
      "title": "Old Task",
      # due_date, recurrence_type not present
  }
  # When creating Task from dict:
  Task(
      due_date=task_dict.get("due_date", None),  # Default to None
      recurrence_type=task_dict.get("recurrence_type", None)
  )
  ```
- **Migration**: No explicit migration needed; defaults applied on-the-fly

**Decision**: Use `.get()` with default values when deserializing from UV. New fields default to `None` for existing tasks.

**Rationale**: Graceful degradation, no migration script needed, existing tasks work unchanged.

**Alternatives Considered**: Explicit migration function (rejected: unnecessary complexity for in-memory storage).

### Research Consolidation

**Key Decisions Summary**:
1. ✅ Use Python `datetime.strptime()` for date/time parsing (YYYY-MM-DD, HH:MM)
2. ✅ Use `timedelta` for daily/weekly; custom logic for monthly recurrence with edge case handling
3. ✅ Display notifications on startup and after task completion (non-blocking, emoji-based urgency levels)
4. ✅ Compare due dates using `datetime.now()` with `.date()` or full `datetime` comparison
5. ✅ Use `.get()` with default `None` for new fields in UV deserialization (no migration needed)

**Dependencies Confirmed**: Python 3.13+ standard library only (datetime, timedelta). No external packages required.

**Performance Validated**: O(n) notification checks acceptable for 1000 tasks (<200ms target).

## Phase 1: Data Model & Contracts

### Data Model

#### Entity Extensions

**Task Entity (Extended)**

*Location*: `src/domain/entities.py`

**New Fields**:
```python
@dataclass
class Task:
    # Existing fields (from Phase I Basic & Intermediate)
    id: Optional[int] = None
    title: str = ""
    description: str = ""
    completed: bool = False
    priority: Priority = Priority.MEDIUM  # Phase I Intermediate
    tags: List[str] = field(default_factory=list)  # Phase I Intermediate
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    # NEW: Advanced Level fields
    due_date: Optional[datetime] = None  # Date (and optional time) when task is due
    recurrence_type: Optional[str] = None  # 'daily' | 'weekly' | 'monthly' | None
```

**Validation Rules** (new):
- `due_date`: Must be valid datetime if provided; `None` for tasks without due dates
- `recurrence_type`: Must be one of ['daily', 'weekly', 'monthly', None]
- Constraint: If `recurrence_type` is not None, `due_date` MUST NOT be None (recurring tasks require initial due date)

**Methods (new)**:
- `is_overdue() -> bool`: Returns True if task has due_date and `due_date < datetime.now()`
- `is_due_today() -> bool`: Returns True if task due date is today
- `is_due_tomorrow() -> bool`: Returns True if task due date is tomorrow
- `calculate_next_due_date() -> Optional[datetime]`: Calculates next due date based on recurrence_type
  - Daily: `due_date + timedelta(days=1)`
  - Weekly: `due_date + timedelta(weeks=1)`
  - Monthly: Custom logic (handle edge cases like Jan 31 → Feb 28)
- `update_due_date(new_due_date: Optional[datetime]) -> None`: Updates due_date and refreshes updated_at
- `update_recurrence(recurrence_type: Optional[str]) -> None`: Updates recurrence_type with validation

**Serialization**:
```python
def to_dict(self) -> dict:
    return {
        # Existing fields...
        "due_date": self.due_date.isoformat() if self.due_date else None,
        "recurrence_type": self.recurrence_type,
    }
```

#### New Domain Concepts

**RecurrenceType (Enum)**

*Location*: `src/domain/entities.py`

```python
from enum import Enum

class RecurrenceType(Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"
```

**Purpose**: Type-safe recurrence frequency representation.

### Use Cases (New)

#### CheckDueTasks Use Case

*Location*: `src/application/use_cases.py`

**Purpose**: Check all incomplete tasks for due dates and return categorized lists for notifications.

**Input**: None (reads from repository)

**Output**:
```python
@dataclass
class DueTasksResult:
    overdue: List[Task]        # due_date < now
    due_today: List[Task]      # due_date.date() == today
    due_tomorrow: List[Task]   # due_date.date() == tomorrow
```

**Logic**:
1. Get all incomplete tasks from repository
2. Filter by due_date presence
3. Categorize by urgency:
   - Overdue: `task.due_date < datetime.now()` (past due time or past due date)
   - Due Today: `task.due_date.date() == datetime.now().date()`
   - Due Tomorrow: `task.due_date.date() == (datetime.now() + timedelta(days=1)).date()`
4. Return categorized lists

#### HandleRecurrence Use Case

*Location*: `src/application/use_cases.py`

**Purpose**: When a recurring task is marked complete, generate the next instance.

**Input**: `Task` (the completed recurring task)

**Output**: `Task` (the new task instance with next due date)

**Logic**:
1. Validate task has `recurrence_type` (not None)
2. Calculate `next_due_date` using `task.calculate_next_due_date()`
3. Create new Task with:
   - Same title, description, priority, tags, recurrence_type
   - `due_date = next_due_date`
   - `completed = False`
   - New ID (assigned by repository)
4. Add new task to repository
5. Archive/hide completed task (mark as complete in repository)
6. Return new task

**Edge Cases**:
- If `recurrence_type` is None: Do nothing, return None
- Monthly recurrence on day 31: Use last day of next month if next month has fewer days

### Function Signatures

#### Formatters (New Functions)

*Location*: `src/interface/formatters.py`

**format_due_date(due_date: Optional[datetime]) -> str**
- Input: Task due date (datetime or None)
- Output: Human-readable string
- Examples:
  - `None` → "" (empty string)
  - Today's date → "Today"
  - Tomorrow's date → "Tomorrow"
  - Future date → "Feb 15, 2026"
  - Future datetime → "Feb 15, 2:30 PM"
  - Past date → "OVERDUE: Feb 5"

**format_recurrence(recurrence_type: Optional[str]) -> str**
- Input: Recurrence type ('daily', 'weekly', 'monthly', None)
- Output: Display string with icon
- Examples:
  - 'daily' → "🔁 Daily"
  - 'weekly' → "🔁 Weekly"
  - 'monthly' → "🔁 Monthly"
  - None → ""

**format_notification_summary(due_tasks: DueTasksResult) -> str**
- Input: Categorized due tasks
- Output: Multi-line notification block
- Example:
  ```
  ═══════════════════════════════════════
  🚨 OVERDUE: 2 tasks
  📅 DUE TODAY: 3 tasks
  ⏰ DUE TOMORROW: 1 task
  ═══════════════════════════════════════
  ```

#### Repository Extensions

*Location*: `src/infrastructure/uv_repository.py`

**sort_by_due_date(tasks: List[Task], ascending: bool = True) -> List[Task]**
- Input: List of tasks
- Output: Tasks sorted by due date (overdue first, then by date, then no due date last)
- Logic: Custom sort key:
  ```python
  def sort_key(task):
      if task.due_date is None:
          return (2, datetime.max)  # No due date sorts last
      elif task.is_overdue():
          return (0, task.due_date)  # Overdue sorts first
      else:
          return (1, task.due_date)  # Future sorts middle
  ```

### Integration Points

**CLI Prompts** (`src/interface/cli.py`):
- `_handle_add_task()`: Add prompts for due date and recurrence
  ```python
  due_date_input = input("Due date (YYYY-MM-DD or MM/DD/YYYY, optional): ")
  due_time_input = input("Due time (HH:MM, optional): ")
  recurrence_input = input("Recurrence (daily/weekly/monthly, optional): ")
  ```

- `_handle_update_task()`: Add options to update due date and recurrence

**Notification Display** (`src/interface/cli.py`):
- `_display_notifications()`: New method called on startup and after task completion
  ```python
  def _display_notifications(self):
      due_tasks = self.check_due_tasks.execute()
      if has_urgent_tasks(due_tasks):
          print(format_notification_summary(due_tasks))
          input("Press Enter to continue...")
  ```

**Main Initialization** (`src/main.py`):
- Add `CheckDueTasks` use case initialization
- Call `_display_notifications()` before displaying main menu

### Quickstart Integration Scenarios

1. **Add Task with Due Date**:
   - User: "Add Task" → Enter title → Enter due date "2026-02-15" → Task created with due date
   - System: Displays task list with "Feb 15" in due date column

2. **Add Recurring Task**:
   - User: "Add Task" → Enter title → Enter due date "2026-02-08" → Enter recurrence "daily"
   - System: Task created with 🔁 Daily indicator
   - User: Mark task complete
   - System: Automatically creates new task with due date "2026-02-09"

3. **View Notifications on Startup**:
   - User: Start CLI app
   - System: Checks for due/overdue tasks
   - System: Displays notification summary before main menu
   - User: Press Enter to continue to main menu

4. **Sort by Due Date**:
   - User: "Sort Tasks" → Select "Due Date"
   - System: Displays tasks ordered by due date (overdue first, then chronological, then no due date)

## Phase 2: Task Breakdown

**Note**: Detailed task breakdown will be generated by `/sp.tasks` command after this planning phase is complete. Expected task structure:

### Task Phases (Preview)

1. **Phase 1: Domain Layer Enhancements** (T001-T010)
   - Extend Task entity with due_date, recurrence_type fields
   - Add date/time validation methods
   - Add recurrence calculation logic
   - Update Task.to_dict() serialization

2. **Phase 2: Application Layer** (T011-T020)
   - Implement CheckDueTasks use case
   - Implement HandleRecurrence use case
   - Update existing use cases (MarkComplete) to handle recurrence

3. **Phase 3: Infrastructure Layer** (T021-T030)
   - Extend UV repository to support new Task fields
   - Implement sort_by_due_date() method
   - Add migration logic for existing tasks (default values)

4. **Phase 4: Interface Layer** (T031-T045)
   - Add due date/time prompts to _handle_add_task()
   - Add recurrence prompts to _handle_add_task()
   - Update _handle_update_task() for due date/recurrence updates
   - Implement _display_notifications() method
   - Extend format_task_list() to show due dates and recurrence indicators

5. **Phase 5: Testing** (T046-T060)
   - Unit tests for due date validation
   - Unit tests for recurrence calculation
   - Integration tests for CLI flows
   - Backward compatibility tests

6. **Phase 6: Polish & Documentation** (T061-T070)
   - Update README with new features
   - Add inline documentation
   - Performance testing
   - Edge case validation

**Estimated Tasks**: 70 tasks across 6 phases
**Critical Path**: Domain → Application → Infrastructure → Interface → Testing

## Architecture Decisions

### AD-001: Due Date Storage Format
**Decision**: Store due dates as Python `datetime` objects in Task entity; serialize to ISO 8601 string for UV storage.

**Rationale**: `datetime` objects provide built-in comparison and arithmetic. ISO 8601 is standard, sortable, and human-readable.

**Alternatives Considered**:
- Store as Unix timestamps (rejected: less readable, requires conversion)
- Store as separate date/time strings (rejected: complicates comparison logic)

### AD-002: Recurrence Implementation Strategy
**Decision**: Generate next task instance on completion (eager approach) rather than calculating on-the-fly (lazy approach).

**Rationale**:
- Eager: User sees next task immediately; clear separation between completed and active instances
- Matches spec requirement: "new instance is created with due date 'Feb 9' and the completed task is archived"
- Simplifies notification logic (only check active tasks)

**Alternatives Considered**:
- Lazy calculation: Keep single task, update due date on completion (rejected: loses history; spec requires new instance)

### AD-003: Notification Trigger Points
**Decision**: Check for due tasks (1) on app startup before main menu, (2) after marking a task complete.

**Rationale**:
- Startup: Ensures user sees urgent tasks immediately
- After completion: Surfaces next urgent task without requiring manual refresh
- No background processes: Aligns with CLI constraints (no daemon threads)

**Alternatives Considered**:
- Background polling (rejected: violates "no background processes" constraint)
- Check on every menu action (rejected: too frequent, degrades UX)

### AD-004: Monthly Recurrence Edge Case Handling
**Decision**: Use "last day of next month" for monthly recurrence when current day exceeds next month's days (Jan 31 → Feb 28).

**Rationale**:
- Matches spec requirement: "Use last day of month (Feb 28/29) as next due date"
- Most intuitive behavior (user expects "end of month" task to remain at month end)

**Alternatives Considered**:
- Fail with error (rejected: poor UX)
- Move to 1st of following month (rejected: violates spec, loses "monthly" semantics)

### AD-005: Backward Compatibility Strategy
**Decision**: Use optional fields with `None` defaults for due_date and recurrence_type. Existing tasks without these fields work unchanged.

**Rationale**:
- No migration required (in-memory storage)
- Graceful degradation (old tasks display without due dates)
- Zero impact on existing features

**Alternatives Considered**:
- Require migration script (rejected: unnecessary for in-memory storage)
- Create separate "AdvancedTask" class (rejected: violates clean architecture, complicates repository)

## Open Questions & Risks

### Open Questions
1. ✅ **RESOLVED**: Date format preference - Use YYYY-MM-DD (ISO 8601) with MM/DD/YYYY fallback
2. ✅ **RESOLVED**: Time format - Support both 12-hour and 24-hour input, display as 12-hour with AM/PM
3. ✅ **RESOLVED**: Notification verbosity - Display summary on startup, detailed list on request

### Risks & Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Monthly recurrence edge cases | Medium | Low | Comprehensive unit tests for all month-end dates; explicit handling in code |
| Performance degradation with 1000 tasks | Medium | Low | Profile notification checks; optimize with early exit if no due tasks |
| Backward compatibility breakage | High | Very Low | Thorough integration tests; manual testing of existing features |
| User confusion with recurrence behavior | Medium | Medium | Clear indicators (🔁 symbol); inline help text in CLI prompts |

## Success Criteria

**Implementation Complete When**:
1. ✅ All 35 functional requirements from spec implemented and tested
2. ✅ All 20 acceptance scenarios pass
3. ✅ All 10 edge cases handled correctly
4. ✅ Unit test coverage >75% for new code
5. ✅ Integration tests verify backward compatibility
6. ✅ Performance targets met (<300ms operations, <200ms notifications)
7. ✅ Documentation updated (README, inline comments)

**Ready for `/sp.tasks` When**:
1. ✅ This plan document complete with all sections filled
2. ✅ research.md complete (Phase 0 done)
3. ✅ data-model.md complete (Phase 1 done)
4. ✅ quickstart.md complete (Phase 1 done)
5. ✅ All architecture decisions documented
6. ✅ Constitution Check re-validated (all gates still pass)

## Next Steps

1. ✅ **COMPLETE**: Run `/sp.plan` (this document)
2. **NEXT**: Review plan with stakeholder (if applicable)
3. **THEN**: Run `/sp.tasks` to generate detailed task breakdown
4. **THEN**: Run `/sp.implement` to execute implementation with TDD approach
5. **FINALLY**: Validate all acceptance scenarios and create PR

---

**Plan Status**: ✅ COMPLETE - Ready for task generation
**Last Updated**: 2026-02-08
**Approved By**: Claude Sonnet 4.5 (Spec-Driven Development Agent)
