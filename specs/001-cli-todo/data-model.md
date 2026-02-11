# Data Model: CLI In-Memory Todo App

**Feature**: 001-cli-todo
**Date**: 2026-02-08
**Phase**: 1 (Design & Contracts)

## Overview

This document defines the domain entities, value objects, and repository interfaces for the CLI Todo application. All definitions are implementation-agnostic and focus on business rules and data integrity.

---

## Core Entities

### Task

**Purpose**: Represents a single todo item with title, description, and completion status.

**Attributes**:

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| id | int | Yes | Unique, positive integer, auto-generated | Auto-assigned starting from 1 |
| title | str | Yes | 1-200 characters, non-empty after trim | N/A |
| description | str | No | 0-2000 characters | "" (empty string) |
| completed | bool | Yes | Boolean value | False |
| created_at | datetime | Yes | ISO 8601 format, UTC timezone | Current timestamp at creation |
| updated_at | datetime | Yes | ISO 8601 format, UTC timezone | Current timestamp, updated on modification |

**Business Rules**:

1. **BR-001**: Title MUST NOT be empty or whitespace-only after trimming
2. **BR-002**: Title MUST be between 1 and 200 characters (inclusive)
3. **BR-003**: Description MUST NOT exceed 2000 characters
4. **BR-004**: Task ID MUST be unique within the task collection
5. **BR-005**: Task ID MUST be auto-generated and never reused after deletion
6. **BR-006**: created_at MUST be set once at creation and never modified
7. **BR-007**: updated_at MUST be updated whenever title, description, or completed status changes
8. **BR-008**: Completion status toggles between True (complete) and False (incomplete)

**State Transitions**:

```
[New Task]
   │
   ├─> created_at set (immutable)
   ├─> updated_at set (mutable)
   ├─> completed = False (default)
   │
   ▼
[Incomplete Task]
   │
   ├─> Update title/description → updated_at refreshed
   ├─> Mark complete → completed = True, updated_at refreshed
   │
   ▼
[Complete Task]
   │
   ├─> Update title/description → updated_at refreshed (completion status retained)
   ├─> Mark complete (toggle) → completed = False, updated_at refreshed
   │
   ▼
[Deleted Task]
   │
   └─> Permanently removed, ID not reused
```

**Validation Rules** (enforced in domain layer):

```python
# Pseudocode validation logic
def validate_task(title: str, description: str):
    # Title validation
    if not title or title.strip() == "":
        raise ValueError("Title cannot be empty")

    if len(title) < 1 or len(title) > 200:
        raise ValueError("Title must be between 1 and 200 characters")

    # Description validation
    if len(description) > 2000:
        raise ValueError("Description cannot exceed 2000 characters")

    return True
```

**Domain Methods**:

1. **create(title: str, description: str = "") -> Task**
   - Factory method to create new Task with auto-generated timestamps
   - Validates title and description
   - Returns Task with completed=False, id=None (assigned by repository)

2. **update_title(new_title: str) -> None**
   - Updates title if valid
   - Refreshes updated_at timestamp
   - Raises ValueError if validation fails

3. **update_description(new_description: str) -> None**
   - Updates description if valid
   - Refreshes updated_at timestamp
   - Raises ValueError if validation fails

4. **toggle_complete() -> None**
   - Inverts completed status (True ↔ False)
   - Refreshes updated_at timestamp

5. **to_dict() -> dict**
   - Serializes Task to dictionary for display or storage
   - ISO 8601 format for timestamps

---

## Repository Interface

### ITaskRepository

**Purpose**: Abstract interface for task storage operations. Implementations handle persistence details (UV in Phase I, PostgreSQL in Phase II).

**Methods**:

1. **add(task: Task) -> Task**
   - **Input**: Task entity (id may be None)
   - **Output**: Task with assigned ID
   - **Behavior**:
     - Assigns unique auto-incremented ID
     - Stores task in repository
     - Returns task with ID populated
   - **Errors**: None (always succeeds for valid Task)

2. **get(task_id: int) -> Optional[Task]**
   - **Input**: Task ID (positive integer)
   - **Output**: Task entity if found, None otherwise
   - **Behavior**: Retrieves task by ID
   - **Errors**: None (returns None for non-existent ID)

3. **get_all() -> List[Task]**
   - **Input**: None
   - **Output**: List of all tasks (may be empty)
   - **Behavior**: Returns all tasks in repository
   - **Order**: No guaranteed order (CLI will sort by ID for display)
   - **Errors**: None (returns empty list if no tasks)

4. **update(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task**
   - **Input**: Task ID, optional new title, optional new description
   - **Output**: Updated Task entity
   - **Behavior**:
     - Retrieves task by ID
     - Updates title if provided (validates)
     - Updates description if provided (validates)
     - Refreshes updated_at timestamp
     - Stores updated task
   - **Errors**:
     - Raises TaskNotFoundError if ID doesn't exist
     - Raises ValueError if both title and description are None
     - Raises ValueError if validation fails (empty title, length violations)

5. **delete(task_id: int) -> bool**
   - **Input**: Task ID (positive integer)
   - **Output**: True if deleted, False if not found
   - **Behavior**: Permanently removes task from repository
   - **Errors**: None (returns False for non-existent ID)

6. **toggle_complete(task_id: int) -> Task**
   - **Input**: Task ID (positive integer)
   - **Output**: Updated Task with toggled completion status
   - **Behavior**:
     - Retrieves task by ID
     - Inverts completed status
     - Refreshes updated_at timestamp
     - Stores updated task
   - **Errors**: Raises TaskNotFoundError if ID doesn't exist

7. **get_next_id() -> int**
   - **Input**: None
   - **Output**: Next available unique ID (positive integer)
   - **Behavior**: Returns auto-incremented ID for new task
   - **Notes**: IDs are never reused after deletion
   - **Errors**: None

**Invariants**:
- Repository MUST maintain ID uniqueness
- Repository MUST preserve task data integrity (no corruption)
- Repository MUST handle concurrent access safely (not applicable for Phase I single-user CLI)

---

## Value Objects (Optional)

**Note**: Value objects provide stronger typing and encapsulation. Implementation may use simple types (int, str) or dedicated value objects based on complexity needs.

### TaskId

**Purpose**: Encapsulates task ID with validation

**Attributes**:
- value: int (positive integer)

**Rules**:
- MUST be positive integer (>= 1)
- Immutable once created

**Usage**: Prevents invalid IDs (negative, zero, non-integer)

### TaskTitle

**Purpose**: Encapsulates task title with validation

**Attributes**:
- value: str (1-200 characters)

**Rules**:
- MUST NOT be empty after trim
- MUST be between 1 and 200 characters

**Usage**: Enforces title constraints at type level

### TaskDescription

**Purpose**: Encapsulates task description with validation

**Attributes**:
- value: str (0-2000 characters)

**Rules**:
- MUST NOT exceed 2000 characters
- Empty string is valid

**Usage**: Enforces description constraints at type level

**Decision**: Value objects are OPTIONAL for Phase I. If implementation complexity is low with simple types, defer value objects to later phases. If validation logic becomes repetitive, introduce value objects for stronger encapsulation.

---

## Data Flow Diagrams

### Add Task Flow

```
User Input (title, description)
   │
   ▼
CLI validates non-empty inputs
   │
   ▼
AddTaskUseCase.execute(title, description)
   │
   ├─> Task.create(title, description)  [Domain validation]
   │   └─> ValueError if invalid
   │
   ├─> repository.add(task)  [Infrastructure]
   │   └─> Assigns ID, stores in UV
   │
   └─> Returns Task with ID
   │
   ▼
CLI displays success message with ID
```

### Update Task Flow

```
User Input (task_id, new_title, new_description)
   │
   ▼
CLI validates numeric ID, at least one field provided
   │
   ▼
UpdateTaskUseCase.execute(task_id, new_title, new_description)
   │
   ├─> repository.update(task_id, ...)  [Infrastructure]
   │   ├─> Retrieves task by ID
   │   │   └─> TaskNotFoundError if not found
   │   ├─> task.update_title(new_title) if provided  [Domain validation]
   │   │   └─> ValueError if invalid
   │   ├─> task.update_description(new_description) if provided  [Domain validation]
   │   │   └─> ValueError if invalid
   │   └─> Stores updated task
   │
   └─> Returns updated Task
   │
   ▼
CLI displays success message with updated details
```

### View Tasks Flow

```
User selects "View Tasks"
   │
   ▼
ViewTasksUseCase.execute()
   │
   ├─> repository.get_all()  [Infrastructure]
   │   └─> Returns List[Task] (may be empty)
   │
   └─> Returns task list
   │
   ▼
CLI formats and displays tasks
   ├─> Empty list → "No tasks found" message
   └─> Non-empty → Table with ID, title, description, status
```

### Delete Task Flow

```
User Input (task_id)
   │
   ▼
CLI validates numeric ID
   │
   ▼
DeleteTaskUseCase.execute(task_id)
   │
   ├─> repository.delete(task_id)  [Infrastructure]
   │   └─> Returns True/False
   │
   └─> Returns success boolean
   │
   ▼
CLI displays success or "not found" message
```

### Mark Complete Flow

```
User Input (task_id)
   │
   ▼
CLI validates numeric ID
   │
   ▼
MarkCompleteUseCase.execute(task_id)
   │
   ├─> repository.toggle_complete(task_id)  [Infrastructure]
   │   ├─> Retrieves task by ID
   │   │   └─> TaskNotFoundError if not found
   │   ├─> task.toggle_complete()  [Domain method]
   │   └─> Stores updated task
   │
   └─> Returns updated Task
   │
   ▼
CLI displays success message with new status
```

---

## Entity Relationships

**Phase I (CLI)**: Single entity (Task) with no relationships. Task Collection is managed by repository, not a separate entity.

**Phase II+ (Web App)**: User-Task relationship will be added:
- User (1) → (N) Tasks
- Task.user_id foreign key references User.id
- Current Task entity design supports adding user_id field without breaking changes

**Phase III+ (Chatbot)**: Conversation-Task relationship may be added:
- Conversation (1) → (N) Tasks
- Task context tracked for chatbot interactions

**Phase V (Cloud)**: Tag-Task many-to-many relationship:
- Task (N) ↔ (N) Tags
- Requires TaskTag junction table
- Current Task entity design supports relationship addition

**Design Principle**: Task entity is foundational and stable. Future phases extend with new relationships and attributes, but core Task structure remains unchanged.

---

## Data Integrity Rules

### Phase I (In-Memory UV)

1. **Atomicity**: Each repository operation is atomic (no partial updates)
2. **Consistency**: Domain validation ensures task data always valid
3. **Isolation**: Single-user CLI, no concurrent access concerns
4. **Durability**: N/A (in-memory storage, data lost on exit)

### Phase II+ (Database)

1. **Foreign Key Constraints**: user_id references users table
2. **Unique Constraints**: (user_id, id) combination unique
3. **Check Constraints**: title length, description length enforced at DB level
4. **Transactions**: Multi-step operations wrapped in database transactions

**Continuity**: Domain validation logic from Phase I remains; database constraints add second layer of integrity enforcement.

---

## Storage Schema (Implementation Guide)

### Phase I (UV Storage)

**Structure**:
```python
# UV storage layout
{
    'tasks': {
        1: {
            'id': 1,
            'title': 'Buy groceries',
            'description': 'Milk, eggs, bread',
            'completed': False,
            'created_at': '2026-02-08T10:30:00Z',
            'updated_at': '2026-02-08T10:30:00Z'
        },
        2: {
            'id': 2,
            'title': 'Write report',
            'description': '',
            'completed': True,
            'created_at': '2026-02-08T11:00:00Z',
            'updated_at': '2026-02-08T12:15:00Z'
        }
        # ... more tasks
    },
    'next_id': 3  # Next ID to assign
}
```

**Access Patterns**:
- Get all tasks: `uv.get('tasks').values()` → O(n)
- Get task by ID: `uv.get('tasks')[task_id]` → O(1)
- Add task: `tasks[next_id] = task_dict; uv.set('next_id', next_id + 1)` → O(1)
- Update task: `tasks[task_id].update(...)` → O(1)
- Delete task: `del tasks[task_id]` → O(1)

### Phase II (PostgreSQL)

**Table Schema**:
```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL CHECK (LENGTH(title) > 0),
    description TEXT CHECK (LENGTH(description) <= 2000),
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_completed ON tasks(completed);
```

**Migration Path**: UVRepository → SQLAlchemyRepository (implements same ITaskRepository interface)

---

## Summary

**Core Entity**: Task (id, title, description, completed, created_at, updated_at)

**Repository Interface**: ITaskRepository (add, get, get_all, update, delete, toggle_complete, get_next_id)

**Key Design Decisions**:
1. Domain validation in Task entity (business rules)
2. Repository abstracts storage details (UV now, PostgreSQL later)
3. Simple types (int, str, bool, datetime) for Phase I; value objects optional
4. Entity design supports Phase II-V extensions without breaking changes

**Validation**: All functional requirements (FR-001 to FR-015) mapped to entity attributes and repository methods.

**Ready for**: contracts/cli-operations.md and quickstart.md creation.
