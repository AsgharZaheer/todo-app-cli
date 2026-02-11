# CLI Todo App - Phase I

> Evolution of Todo Project: Phase I - CLI In-Memory Todo App

A command-line todo application with in-memory storage using Python 3.13+ and UV for state management. Built following spec-driven development principles with clean architecture for future phase extensions.

## Overview

This is Phase I of a 5-phase project that evolves from a simple CLI app to a distributed AI-powered cloud-native system. Phase I focuses on core todo functionality with an interactive command-line interface.

**Key Features**:
- ✅ Add tasks with title and description
- ✅ View all tasks in formatted list
- ✅ Update task title/description by ID
- ✅ Mark tasks as complete/incomplete (toggle)
- ✅ Delete tasks permanently
- ✅ Interactive menu-driven interface

**Important**: Phase I stores all data in memory. Tasks will be **lost when you exit** the application. Database persistence is added in Phase II.

## Prerequisites

- **Python 3.13+** installed on your system
- **UV library** (User Variables) for state management
- Terminal/command prompt access

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd todo-app-phase1
```

### 2. Create virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -e ".[dev]"
```

Or manually:
```bash
pip install uv pytest pytest-cov pytest-mock
```

## Usage

### Run the application

```bash
python src/main.py
```

### Main Menu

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

### Example Session

```bash
# Start the app
$ python src/main.py

# Select "2" to add a task
Enter your choice (1-6): 2
Enter title: Buy groceries
Enter description (optional): Milk, eggs, bread
✓ Task created successfully! ID: 1

# Select "1" to view tasks
Enter your choice (1-6): 1
┌────┬─────────────────┬──────────────────┬────────┐
│ ID │ Title           │ Description      │ Status │
├────┼─────────────────┼──────────────────┼────────┤
│  1 │ Buy groceries   │ Milk, eggs, ...  │ ○      │
└────┴─────────────────┴──────────────────┴────────┘

# Select "5" to mark complete
Enter your choice (1-6): 5
Enter task ID: 1
✓ Task status updated! Status: Complete ✓

# Select "6" to exit
Enter your choice (1-6): 6
Thank you for using CLI Todo App!
⚠️  REMINDER: All data is in-memory and has NOT been saved.
Goodbye! 👋
```

## Development

### Project Structure

```
src/
├── domain/              # Domain entities and business logic
│   ├── __init__.py
│   └── entities.py      # Task entity with validation
├── application/         # Use cases and interfaces
│   ├── __init__.py
│   ├── exceptions.py    # Custom exceptions
│   ├── interfaces.py    # ITaskRepository interface
│   └── use_cases.py     # CRUD use cases
├── infrastructure/      # External dependencies
│   ├── __init__.py
│   └── uv_repository.py # UV-based repository implementation
├── interface/           # User interface adapters
│   ├── __init__.py
│   ├── cli.py           # CLI menu and interaction
│   └── formatters.py    # Display formatting
└── main.py              # Application entry point

tests/
├── unit/                # Unit tests
│   ├── __init__.py
│   ├── test_domain.py
│   ├── test_use_cases.py
│   └── test_uv_repository.py
├── integration/         # Integration tests
│   ├── __init__.py
│   └── test_cli_flows.py
└── conftest.py          # pytest configuration
```

### Running Tests

```bash
# Run all tests with coverage
pytest tests/ -v --cov=src

# Run specific test file
pytest tests/unit/test_domain.py -v

# Run tests by story
pytest tests/ -k "test_us1" -v

# Generate HTML coverage report
pytest tests/ --cov=src --cov-report=html
open htmlcov/index.html  # View coverage report
```

### Code Quality

```bash
# Check test coverage
pytest tests/ --cov=src --cov-report=term-missing

# Run specific test suite
pytest tests/unit/ -v              # Unit tests only
pytest tests/integration/ -v        # Integration tests only
```

## Architecture

This project follows **Clean Architecture** principles:

1. **Domain Layer**: Pure business logic (Task entity, validation)
2. **Application Layer**: Use cases and interfaces (ITaskRepository)
3. **Infrastructure Layer**: External dependencies (UV repository)
4. **Interface Layer**: User-facing adapters (CLI)

**Key Principle**: Dependencies point inward. Domain knows nothing about infrastructure.

## Features

### Basic Operations (Phase I)

- **Add Task**: Create task with required title (1-200 chars) and optional description (0-2000 chars)
- **View Tasks**: Display all tasks in formatted table with ID, title, description, and completion status
- **Update Task**: Modify task title and/or description by ID
- **Mark as Complete**: Toggle task completion status (incomplete ↔ complete)
- **Delete Task**: Permanently remove task by ID (ID not reused)
- **Exit**: Graceful termination with data loss warning

### Validation Rules

- Title: Required, 1-200 characters, non-empty after trim
- Description: Optional, 0-2000 characters
- Task ID: Positive integer, must exist for update/delete/mark operations
- Menu choice: Integer 1-6

## Limitations (Phase I)

- ✗ No data persistence (all tasks lost on exit)
- ✗ No multi-user support
- ✗ No search, filter, or sort
- ✗ No priorities, tags, or due dates
- ✗ No undo/redo functionality
- ✗ Maximum ~1000 tasks for optimal performance

These limitations are addressed in future phases (Phase II-V).

## Future Phases

- **Phase II**: Full-stack web app (Next.js + FastAPI + PostgreSQL)
- **Phase III**: AI-powered chatbot (OpenAI Agents + MCP Server)
- **Phase IV**: Local Kubernetes deployment (Minikube + Helm)
- **Phase V**: Cloud deployment with advanced features (Kafka + Dapr + CI/CD)

## Contributing

This project follows **Spec-Driven Development**:
1. All features start with a specification (`specs/`)
2. Code is generated by Claude Code (AI-assisted)
3. No manual code writing (constitutional requirement)
4. All changes must be traceable to specifications

See `Constitution.md` and `CLAUDE.md` for governance and contribution guidelines.

## License

Phase I: Educational demonstration of spec-driven AI-assisted development.

## Acknowledgments

**Generated by**: Claude Code (Claude Sonnet 4.5)
**Governance**: `.specify/memory/constitution.md`
**Attribution**: All code co-authored by Claude Code per constitutional requirements.

---

**Happy task managing! 🎯**

*Remember: Your tasks will be lost when you exit. Phase II brings persistence!*
