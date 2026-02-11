# Quickstart Guide: CLI Todo App

**Feature**: Phase I - CLI In-Memory Todo App
**Version**: 1.0.0
**Date**: 2026-02-08

## Overview

Welcome to the CLI Todo App! This is a simple command-line application for managing your daily tasks. It's designed as an educational project to demonstrate spec-driven development with AI-assisted code generation.

**Key Features**:
- ✅ Add tasks with title and description
- ✅ View all tasks in a formatted list
- ✅ Update existing task details
- ✅ Delete tasks you no longer need
- ✅ Mark tasks as complete or incomplete
- ✅ Clean, interactive menu-driven interface

**Important**: This Phase I version stores all data in memory. Your tasks will be **lost when you exit** the application. Database persistence will be added in Phase II.

---

## Prerequisites

### System Requirements

- **Python 3.13 or higher** installed on your system
- **Terminal/Command Prompt** access
- **UV library** (User Variables) - installation instructions below

### Supported Platforms

- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 20.04+, Fedora 35+, or equivalent)

---

## Installation

### Step 1: Verify Python Installation

Open your terminal and check your Python version:

```bash
python --version
```

You should see output like:
```
Python 3.13.0
```

If you don't have Python 3.13+, download it from [python.org](https://www.python.org/downloads/).

### Step 2: Install UV Library

Install the UV (User Variables) library using pip:

```bash
pip install uv
```

**Verification**: Confirm UV installed successfully:
```bash
python -c "import uv; print('UV installed successfully')"
```

### Step 3: Get the Application

**Option A: Clone the repository** (if using Git):
```bash
git clone <repository-url>
cd todo-app-phase1
```

**Option B: Download and extract** (if provided as ZIP):
```bash
# Extract the ZIP file to a folder
cd todo-app-phase1
```

### Step 4: Verify Project Structure

Ensure your directory looks like this:
```
todo-app-phase1/
├── src/
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   ├── interface/
│   └── main.py
├── tests/
├── specs/
├── README.md
└── pyproject.toml
```

---

## Running the Application

### Launch the CLI

From the project root directory, run:

```bash
python src/main.py
```

You should see the welcome screen and main menu:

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

---

## Usage Examples

### Example 1: Adding Your First Task

1. **Start the application**: `python src/main.py`

2. **Select "Add Task"** (option 2):
   ```
   Enter your choice (1-6): 2
   ```

3. **Enter task details**:
   ```
   === Add Task ===
   Enter title: Buy groceries
   Enter description (optional): Milk, eggs, bread

   ✓ Task created successfully! ID: 1

   Task Details:
     Title: Buy groceries
     Description: Milk, eggs, bread
     Status: Incomplete
     Created: 2026-02-08 15:30:00

   [Press Enter to continue]
   ```

4. **Return to menu** and repeat to add more tasks

### Example 2: Viewing Your Task List

1. **Select "View Tasks"** (option 1):
   ```
   Enter your choice (1-6): 1
   ```

2. **See your tasks**:
   ```
   === View Tasks ===

   ┌────┬─────────────────────┬─────────────────────┬────────┐
   │ ID │ Title               │ Description         │ Status │
   ├────┼─────────────────────┼─────────────────────┼────────┤
   │  1 │ Buy groceries       │ Milk, eggs, bread   │ ○      │
   │  2 │ Write report        │ Q4 summary          │ ○      │
   │  3 │ Call dentist        │                     │ ○      │
   └────┴─────────────────────┴─────────────────────┴────────┘

   Legend: ✓ = Complete | ○ = Incomplete

   [Press Enter to continue]
   ```

### Example 3: Marking a Task Complete

1. **Select "Mark as Complete"** (option 5):
   ```
   Enter your choice (1-6): 5
   ```

2. **Enter the task ID**:
   ```
   === Mark as Complete ===
   Enter task ID: 1

   ✓ Task status updated!

   Task Details:
     ID: 1
     Title: Buy groceries
     Status: Incomplete → Complete ✓
     Last Updated: 2026-02-08 16:00:00

   [Press Enter to continue]
   ```

3. **View tasks again** to see the updated status (✓ instead of ○)

### Example 4: Updating a Task

1. **Select "Update Task"** (option 3):
   ```
   Enter your choice (1-6): 3
   ```

2. **Enter task ID and new details**:
   ```
   === Update Task ===
   Enter task ID: 2
   Enter new title (leave empty to keep current): Write quarterly report
   Enter new description (leave empty to keep current): Q4 financial summary with charts

   ✓ Task updated successfully!

   Updated Task Details:
     ID: 2
     Title: Write quarterly report [UPDATED]
     Description: Q4 financial summary with charts
     Status: Incomplete
     Last Updated: 2026-02-08 16:05:00

   [Press Enter to continue]
   ```

   **Tip**: Leave a field empty to keep the current value

### Example 5: Deleting a Task

1. **Select "Delete Task"** (option 4):
   ```
   Enter your choice (1-6): 4
   ```

2. **Enter task ID to delete**:
   ```
   === Delete Task ===
   Enter task ID to delete: 3

   ✓ Task deleted successfully!

   Deleted Task:
     ID: 3
     Title: Call dentist
     Description: Schedule annual checkup

   ⚠️  This action cannot be undone.

   [Press Enter to continue]
   ```

### Example 6: Exiting the Application

1. **Select "Exit"** (option 6):
   ```
   Enter your choice (1-6): 6

   Thank you for using CLI Todo App!

   ⚠️  REMINDER: All data is in-memory and has NOT been saved.
       Your tasks will be lost when this application closes.

       In Phase II, we'll add database persistence.

   Goodbye! 👋
   ```

2. **Application closes**, all tasks are cleared from memory

---

## Common Tasks & Tips

### Task Management Workflow

**Recommended workflow for daily use**:

1. **Start your day**: Launch the app and view tasks
2. **Add new tasks**: Capture todos as they come up
3. **Review progress**: Check completed vs incomplete tasks
4. **Update details**: Refine tasks as plans change
5. **Mark complete**: Toggle status as you finish tasks
6. **Clean up**: Delete tasks that are no longer relevant
7. **End of day**: Remember to note important tasks elsewhere (data won't persist!)

### Power User Tips

1. **Batch Add Tasks**: Add multiple tasks in one session by repeatedly selecting "Add Task"
2. **Quick Review**: Use "View Tasks" before updating/deleting to see current IDs
3. **Toggle Complete**: Mark a task complete, then mark it again to toggle back to incomplete
4. **Empty Description**: Skip description prompts by pressing Enter (perfectly valid!)
5. **Long Titles/Descriptions**: The app truncates display but stores full text (up to limits)

### Input Validation

The app validates your inputs to prevent errors:

| Field | Validation Rule | Example Error |
|-------|----------------|---------------|
| **Title** | Required, 1-200 characters | "Title cannot be empty" |
| **Description** | Optional, 0-2000 characters | "Description exceeds 2000 characters" |
| **Task ID** | Must be numeric and exist | "Task with ID 99 not found" |
| **Menu Choice** | Must be 1-6 | "Invalid choice. Please enter 1-6" |

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'uv'"

**Solution**: UV library not installed. Run:
```bash
pip install uv
```

### Issue: "Python version 3.12 detected, 3.13+ required"

**Solution**: Upgrade Python to 3.13 or higher:
- Download from [python.org](https://www.python.org/downloads/)
- Or use package manager: `brew install python@3.13` (macOS) or `apt install python3.13` (Ubuntu)

### Issue: Unicode characters (✓/○) display incorrectly

**Solution**: Terminal doesn't support UTF-8. The app should automatically fall back to ASCII ([X]/[ ]), but if not:
- **Windows**: Use Windows Terminal (not cmd.exe)
- **macOS/Linux**: Ensure `LANG` environment variable set to `*.UTF-8`

### Issue: "Task not found" when ID should exist

**Solution**: Check current task IDs:
1. Select "View Tasks" to see all task IDs
2. Note: Deleted task IDs are NOT reused
3. Example: If you delete task 3, the next new task will be ID 4 (or higher), not 3

### Issue: Application crashes or unexpected errors

**Solution**: Report the issue:
1. Note the operation you were performing
2. Copy any error messages displayed
3. Check `specs/001-cli-todo/spec.md` for expected behavior
4. File an issue with details

---

## Limitations (Phase I)

### Known Limitations

1. **No Data Persistence**: All tasks lost on exit (by design for Phase I)
2. **Single User**: No user accounts or task isolation
3. **No Search/Filter**: Must browse full task list
4. **No Priorities/Tags**: Basic task fields only
5. **No Due Dates**: No time-based task management
6. **In-Memory Only**: Maximum ~1000 tasks for optimal performance

### Coming in Future Phases

- **Phase II**: Database persistence, multi-user support, REST API
- **Phase III**: AI chatbot interface, natural language task management
- **Phase IV**: Kubernetes deployment, containerization
- **Phase V**: Advanced features (priorities, tags, due dates, reminders, search)

---

## Testing the Application

### Manual Testing Checklist

**Basic Operations** (5 minutes):
- [ ] Launch app → See main menu
- [ ] Add 3 tasks with different titles/descriptions
- [ ] View tasks → See all 3 tasks listed
- [ ] Update task 2 title
- [ ] Mark task 1 as complete
- [ ] Delete task 3
- [ ] View tasks → Verify changes reflected
- [ ] Exit → See data loss warning

**Edge Cases** (5 minutes):
- [ ] Try adding task with empty title → Error message
- [ ] Try adding task with 250-character title → Error message
- [ ] Try updating non-existent task ID → Error message
- [ ] Try entering "abc" for task ID → Error message
- [ ] Try invalid menu choice (0, 7, "test") → Error message

**Stress Test** (optional):
- [ ] Add 100 tasks in a row
- [ ] View tasks → Verify responsive display
- [ ] Update/delete/mark tasks → Verify operations still fast

### Automated Tests (Developers)

Run the full test suite:

```bash
# Install pytest if not already installed
pip install pytest pytest-cov

# Run all tests with coverage
pytest tests/ -v --cov=src

# Expected: All tests pass, >90% coverage
```

---

## FAQ

### Q: Why is my data lost when I exit?

**A**: Phase I is designed as an in-memory application for educational purposes. Data persistence (database storage) will be added in Phase II. For now, note important tasks elsewhere if needed.

### Q: Can I use this for real task management?

**A**: Phase I is best for short-term, single-session task tracking. For long-term use, wait for Phase II with database persistence, or manually backup tasks by copying them elsewhere.

### Q: How many tasks can I create?

**A**: The app is tested up to 1000 tasks. Performance may degrade beyond that due to in-memory storage limits.

### Q: Can multiple users use this simultaneously?

**A**: No, Phase I is single-user only. Multi-user support with authentication will be added in Phase II.

### Q: Can I import/export tasks?

**A**: Not in Phase I. Import/export features are out of scope but may be considered for Phase II+.

### Q: What if I find a bug?

**A**: Please report bugs with:
1. Steps to reproduce the error
2. Expected behavior (reference spec.md)
3. Actual behavior observed
4. Your Python version and OS

---

## Next Steps

### For End Users

1. **Use the app** for daily task management (within a single session)
2. **Provide feedback** on usability and feature requests
3. **Wait for Phase II** for persistence and web interface

### For Developers

1. **Review the code** in `src/` to understand clean architecture implementation
2. **Run tests** to validate functionality: `pytest tests/ -v --cov=src`
3. **Check specs** in `specs/001-cli-todo/` for detailed design documentation
4. **Contribute** by following the spec-driven development process

### Learning Resources

- **Feature Spec**: `specs/001-cli-todo/spec.md` - User requirements and acceptance criteria
- **Implementation Plan**: `specs/001-cli-todo/plan.md` - Architecture and design decisions
- **Data Model**: `specs/001-cli-todo/data-model.md` - Entity definitions and validation rules
- **CLI Contracts**: `specs/001-cli-todo/contracts/cli-operations.md` - Detailed operation specifications

---

## Support & Contribution

### Getting Help

- **Documentation**: Check `specs/` folder for detailed specifications
- **Issues**: Review known limitations section above
- **Community**: Refer to project README for community links

### Contributing

This project follows **Spec-Driven Development**:
1. All features start with a specification in `specs/`
2. Code is generated by Claude Code (AI-assisted)
3. No manual code writing (constitutional requirement)
4. All changes must be traceable to specs

See `Constitution.md` and `CLAUDE.md` for governance and contribution guidelines.

---

## License & Acknowledgments

**Project**: Evolution of Todo App - Phase I
**Purpose**: Educational demonstration of spec-driven AI-assisted development
**Generated**: By Claude Code (Claude Sonnet 4.5)
**Governance**: See `.specify/memory/constitution.md`

**Attribution**: All code co-authored by Claude Code per constitutional requirements.

---

**Happy task managing! 🎯**

*Remember: Your tasks will be lost when you exit. Phase II brings persistence!*
