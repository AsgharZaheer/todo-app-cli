"""Main entry point for CLI Todo App.

This module serves as the composition root, instantiating all dependencies
and starting the CLI application.
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.application.use_cases import (
    AddTask, ViewTasks, UpdateTask, MarkComplete, DeleteTask,
    SearchTasks, FilterTasks, SortTasks, CheckDueTasks, HandleRecurrence
)
from src.infrastructure.uv_repository import UVRepository
from src.interface.cli import CLI


def main() -> None:
    """Main function - composition root and application entry point.

    Instantiates all dependencies following dependency injection pattern:
    1. Infrastructure layer (UVRepository)
    2. Application layer (Use cases with injected repository)
    3. Interface layer (CLI with injected use cases)
    4. Start CLI application
    """
    try:
        # Instantiate infrastructure (data persistence)
        repository = UVRepository()

        # Instantiate application use cases (business logic)
        add_task = AddTask(repository)
        view_tasks = ViewTasks(repository)
        update_task = UpdateTask(repository)
        mark_complete = MarkComplete(repository)
        delete_task = DeleteTask(repository)
        search_tasks = SearchTasks(repository)
        filter_tasks = FilterTasks(repository)
        sort_tasks = SortTasks(repository)
        check_due_tasks = CheckDueTasks(repository)
        handle_recurrence = HandleRecurrence(repository)

        # Instantiate interface (user interaction)
        cli = CLI(
            add_task=add_task,
            view_tasks=view_tasks,
            update_task=update_task,
            mark_complete=mark_complete,
            delete_task=delete_task,
            search_tasks=search_tasks,
            filter_tasks=filter_tasks,
            sort_tasks=sort_tasks,
            check_due_tasks=check_due_tasks,
            handle_recurrence=handle_recurrence,
        )

        # Start the application
        cli.start()

    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nFatal error: {e}")
        print("Application will exit.")
        sys.exit(1)


if __name__ == "__main__":
    main()
