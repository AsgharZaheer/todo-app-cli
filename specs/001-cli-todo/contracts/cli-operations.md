# CLI Operations Contract

**Feature**: 001-cli-todo
**Date**: 2026-02-08
**Phase**: 1 (Design & Contracts)

## Overview

This document defines the command-line interface operations, input/output specifications, and error handling contracts for the CLI Todo application. These contracts ensure consistent user experience and form the basis for integration tests.

---

## Menu System

### Main Menu Display

**Trigger**: Application start, after each operation completes

**Output Format**:
```
Welcome to CLI Todo App
⚠️  Note: All data is in-memory and will be lost when you exit.

Main Menu:
1. View Tasks
2. Add Task
3. Update Task
4. Delete Task
5. Mark as Complete
6. Exit

Enter your choice (1-6):
```

**Input Handling**:
- **Valid Input**: Integer 1-6 → Execute corresponding operation
- **Invalid Input** (non-numeric): Display error and re-display menu
- **Invalid Input** (out of range): Display error and re-display menu

**Error Messages**:
```
❌ Invalid choice. Please enter a number between 1 and 6.
```

---

## Operation 1: View Tasks

### Inputs

**Menu Selection**: `1`

**Additional Prompts**: None

### Outputs

**Scenario A: No tasks exist**
```
=== View Tasks ===

No tasks found. Use 'Add Task' to create your first task.

[Press Enter to continue]
```

**Scenario B: Tasks exist**
```
=== View Tasks ===

┌────┬─────────────────────────────┬──────────────────────────────┬──────────┐
│ ID │ Title                       │ Description                  │ Status   │
├────┼─────────────────────────────┼──────────────────────────────┼──────────┤
│  1 │ Buy groceries               │ Milk, eggs, bread            │ ○        │
│  2 │ Write report                │ Q4 financial summary         │ ✓        │
│  3 │ Call dentist                │                              │ ○        │
└────┴─────────────────────────────┴──────────────────────────────┴──────────┘

Legend: ✓ = Complete | ○ = Incomplete

[Press Enter to continue]
```

**Formatting Rules**:
1. Tasks sorted by ID (ascending)
2. Title column: Max 30 chars, truncate with "..." if exceeds
3. Description column: Max 30 chars, truncate with "..." if exceeds, "(empty)" if no description
4. Status column: ✓ for complete, ○ for incomplete
5. Table borders use box-drawing characters (optional, can fallback to ASCII)

**ASCII Fallback** (for limited terminals):
```
=== View Tasks ===

ID  | Title                         | Description                   | Status
----|-------------------------------|-------------------------------|--------
1   | Buy groceries                 | Milk, eggs, bread             | [ ]
2   | Write report                  | Q4 financial summary          | [X]
3   | Call dentist                  |                               | [ ]

Legend: [X] = Complete | [ ] = Incomplete

[Press Enter to continue]
```

### Performance Contract

- **Response Time**: <100ms for up to 1000 tasks
- **Memory**: O(n) where n = number of tasks
- **Behavior**: Read-only, no state changes

---

## Operation 2: Add Task

### Inputs

**Menu Selection**: `2`

**Prompt Sequence**:
```
=== Add Task ===
Enter title: <user input>
Enter description (optional): <user input>
```

**Input Validation**:
- **Title**:
  - Required (cannot be empty or whitespace-only)
  - 1-200 characters after trimming
- **Description**:
  - Optional (can be empty)
  - 0-2000 characters

### Outputs

**Success**:
```
✓ Task created successfully! ID: 5

Task Details:
  Title: Buy groceries
  Description: Milk, eggs, bread
  Status: Incomplete
  Created: 2026-02-08 15:30:00

[Press Enter to continue]
```

**Validation Error: Empty Title**
```
❌ Error: Title cannot be empty. Please provide a valid title.

[Press Enter to return to menu]
```

**Validation Error: Title Too Long**
```
❌ Error: Title exceeds 200 characters (current: 245). Please shorten your title.

[Press Enter to return to menu]
```

**Validation Error: Description Too Long**
```
❌ Error: Description exceeds 2000 characters (current: 2150). Please shorten your description.

[Press Enter to return to menu]
```

### State Changes

- **New task added** to repository with auto-generated ID
- **next_id incremented** for future tasks
- **created_at and updated_at timestamps** set to current time
- **completed status** set to False (default)

### Performance Contract

- **Response Time**: <50ms (simple in-memory operation)
- **Behavior**: Idempotent (each call creates distinct task)

---

## Operation 3: Update Task

### Inputs

**Menu Selection**: `3`

**Prompt Sequence**:
```
=== Update Task ===
Enter task ID: <user input>
Enter new title (leave empty to keep current): <user input>
Enter new description (leave empty to keep current): <user input>
```

**Input Validation**:
- **Task ID**:
  - Must be numeric positive integer
  - Must exist in repository
- **Title** (if provided):
  - 1-200 characters after trimming
  - If empty, current title retained
- **Description** (if provided):
  - 0-2000 characters
  - If empty, current description retained
- **At least one field** (title or description) must be provided for update

### Outputs

**Success**:
```
✓ Task updated successfully!

Updated Task Details:
  ID: 2
  Title: Buy organic groceries [UPDATED]
  Description: Milk, eggs, bread, bananas
  Status: Incomplete
  Last Updated: 2026-02-08 15:45:00

[Press Enter to continue]
```

**Error: Task Not Found**
```
❌ Error: Task with ID 99 not found. Please check the ID and try again.

Tip: Use 'View Tasks' to see all available task IDs.

[Press Enter to return to menu]
```

**Error: Invalid ID Format**
```
❌ Error: Invalid task ID 'abc'. Please enter a numeric ID.

[Press Enter to return to menu]
```

**Error: No Fields Provided**
```
❌ Error: No changes specified. Please provide at least a new title or description.

[Press Enter to return to menu]
```

**Error: Title Validation Failed**
```
❌ Error: Title exceeds 200 characters (current: 215). Please shorten your title.

[Press Enter to return to menu]
```

**Error: Description Validation Failed**
```
❌ Error: Description exceeds 2000 characters (current: 2050). Please shorten your description.

[Press Enter to return to menu]
```

### State Changes

- **Task title updated** if new title provided and valid
- **Task description updated** if new description provided and valid
- **updated_at timestamp refreshed** to current time
- **completed status and created_at unchanged**

### Performance Contract

- **Response Time**: <50ms (O(1) dictionary lookup + update)
- **Behavior**: Idempotent for same inputs

---

## Operation 4: Delete Task

### Inputs

**Menu Selection**: `4`

**Prompt Sequence**:
```
=== Delete Task ===
Enter task ID to delete: <user input>
```

**Input Validation**:
- **Task ID**:
  - Must be numeric positive integer
  - Must exist in repository

### Outputs

**Success**:
```
✓ Task deleted successfully!

Deleted Task:
  ID: 3
  Title: Call dentist
  Description: Schedule annual checkup

⚠️  This action cannot be undone.

[Press Enter to continue]
```

**Error: Task Not Found**
```
❌ Error: Task with ID 99 not found. Nothing to delete.

Tip: Use 'View Tasks' to see all available task IDs.

[Press Enter to return to menu]
```

**Error: Invalid ID Format**
```
❌ Error: Invalid task ID 'xyz'. Please enter a numeric ID.

[Press Enter to return to menu]
```

### State Changes

- **Task permanently removed** from repository
- **Task ID NOT reused** for future tasks (IDs continue incrementing)
- **No cascade effects** (no related entities in Phase I)

### Performance Contract

- **Response Time**: <50ms (O(1) dictionary delete)
- **Behavior**: Idempotent (second delete with same ID returns "not found")

---

## Operation 5: Mark as Complete

### Inputs

**Menu Selection**: `5`

**Prompt Sequence**:
```
=== Mark as Complete ===
Enter task ID: <user input>
```

**Input Validation**:
- **Task ID**:
  - Must be numeric positive integer
  - Must exist in repository

### Outputs

**Success: Marked Complete**
```
✓ Task status updated!

Task Details:
  ID: 1
  Title: Buy groceries
  Status: Incomplete → Complete ✓
  Last Updated: 2026-02-08 16:00:00

[Press Enter to continue]
```

**Success: Marked Incomplete (Toggle)**
```
✓ Task status updated!

Task Details:
  ID: 1
  Title: Buy groceries
  Status: Complete → Incomplete ○
  Last Updated: 2026-02-08 16:05:00

[Press Enter to continue]
```

**Error: Task Not Found**
```
❌ Error: Task with ID 99 not found. Please check the ID and try again.

Tip: Use 'View Tasks' to see all available task IDs.

[Press Enter to return to menu]
```

**Error: Invalid ID Format**
```
❌ Error: Invalid task ID 'test'. Please enter a numeric ID.

[Press Enter to return to menu]
```

### State Changes

- **completed status toggled** (False → True OR True → False)
- **updated_at timestamp refreshed** to current time
- **Title, description, and created_at unchanged**

### Performance Contract

- **Response Time**: <50ms (O(1) lookup + toggle)
- **Behavior**: Idempotent toggle (applying twice returns to original state)

---

## Operation 6: Exit

### Inputs

**Menu Selection**: `6`

**Additional Prompts**: None

### Outputs

**Always**:
```
Thank you for using CLI Todo App!

⚠️  REMINDER: All data is in-memory and has NOT been saved.
    Your tasks will be lost when this application closes.

    In Phase II, we'll add database persistence.

Goodbye! 👋

[Application terminates]
```

### State Changes

- **Application terminates** gracefully
- **All task data lost** (in-memory storage cleared)
- **No cleanup required** (UV state managed by Python runtime)

### Performance Contract

- **Response Time**: Immediate (<10ms)
- **Behavior**: Clean shutdown, no error messages

---

## Error Handling Strategy

### Error Categories

| Category | Handling Approach | User Experience |
|----------|------------------|-----------------|
| **Input Format Errors** | Validate at CLI layer, prompt retry | Clear message explaining expected format |
| **Validation Errors** | Catch domain exceptions, display reason | Explain constraint violated (length, empty, etc.) |
| **Not Found Errors** | Check existence before operation | Friendly "not found" message with tip |
| **System Errors** | Catch unexpected exceptions, log, graceful fallback | Generic error message, return to menu |

### Error Message Format

**Template**:
```
❌ Error: <Clear description of problem>

<Optional: Helpful tip or guidance>

[Press Enter to <action>]
```

**Examples**:
- ❌ Error: Title cannot be empty. Please provide a valid title.
- ❌ Error: Task with ID 99 not found. Please check the ID and try again.
- ❌ Error: Description exceeds 2000 characters (current: 2150). Please shorten your description.

### Recovery Actions

1. **Validation Errors**: Return to menu (no partial state changes)
2. **Not Found Errors**: Return to menu (idempotent)
3. **System Errors**: Log error, display generic message, return to menu safely

---

## Integration Test Scenarios

### Scenario 1: Happy Path (Complete CRUD Cycle)

**Steps**:
1. Launch app → See main menu
2. Select `1` (View Tasks) → "No tasks found" message
3. Select `2` (Add Task) → Enter "Buy milk" / "From store" → Task ID 1 created
4. Select `2` (Add Task) → Enter "Call John" / "" → Task ID 2 created
5. Select `1` (View Tasks) → See 2 tasks listed
6. Select `3` (Update Task) → ID 1 → New title "Buy organic milk" → Success
7. Select `5` (Mark Complete) → ID 1 → Marked complete
8. Select `1` (View Tasks) → Task 1 shows complete (✓), Task 2 incomplete (○)
9. Select `4` (Delete Task) → ID 2 → Deleted successfully
10. Select `1` (View Tasks) → Only Task 1 remains
11. Select `6` (Exit) → Goodbye message, app terminates

**Expected**: All operations succeed, state consistent throughout

### Scenario 2: Validation Error Handling

**Steps**:
1. Select `2` (Add Task) → Enter "" (empty) / "Test" → Error: empty title
2. Select `2` (Add Task) → Enter "<201-char string>" / "" → Error: title too long
3. Select `3` (Update Task) → ID 999 → Error: task not found
4. Select `3` (Update Task) → ID "abc" → Error: invalid ID format
5. Select `5` (Mark Complete) → ID 999 → Error: task not found

**Expected**: All errors caught gracefully, return to menu, no crashes

### Scenario 3: Edge Cases

**Steps**:
1. Select `2` (Add Task) → Enter "Task" / "<2001-char string>" → Error: description too long
2. Add 5 tasks → Delete task ID 3 → Add new task → New task ID = 6 (not reusing 3)
3. Add task with Unicode title "日本語タスク" → Success, displayed correctly
4. Add task with special chars in title "Fix bug #42 (urgent!)" → Success
5. Mark task complete → Mark same task complete again → Toggles back to incomplete

**Expected**: All edge cases handled correctly per specifications

---

## CLI User Experience Guidelines

### Consistency Rules

1. **Prompt Format**: Always use "Enter <field>:" for input prompts
2. **Success Messages**: Always start with "✓" for successful operations
3. **Error Messages**: Always start with "❌ Error:" for failures
4. **Warnings**: Use "⚠️" for important notices (data loss warning)
5. **Section Headers**: Use "=== <Operation Name> ===" to clearly separate operations
6. **Continuation**: Always prompt "[Press Enter to continue]" before returning to menu

### Accessibility Considerations

1. **ASCII Fallback**: Provide simple [X]/[ ] alternatives to ✓/○ if Unicode not supported
2. **Color-Free**: Do not rely on color for critical information (terminal may not support)
3. **Screen Reader Friendly**: Use clear text labels, avoid ASCII art
4. **Keyboard Only**: All interactions via keyboard input (no mouse)

### Performance Expectations

- **Menu Display**: <100ms
- **Add Task**: <50ms
- **Update Task**: <50ms
- **Delete Task**: <50ms
- **Mark Complete**: <50ms
- **View Tasks**: <100ms for 1000 tasks

---

## Summary

**6 CLI Operations Defined**:
1. View Tasks - Display all tasks in formatted table
2. Add Task - Create new task with title and optional description
3. Update Task - Modify existing task title and/or description
4. Delete Task - Permanently remove task by ID
5. Mark as Complete - Toggle task completion status
6. Exit - Graceful shutdown with data loss warning

**Input/Output Contracts**: Fully specified for all operations, success cases, and error cases

**Error Handling**: Comprehensive strategy for validation, not found, and system errors

**Integration Tests**: 3 scenarios cover happy path, validation, and edge cases

**Ready for**: Implementation phase (task generation via `/sp.tasks`)
