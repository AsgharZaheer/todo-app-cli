"""Command-line interface for CLI Todo App.

This module implements the interactive CLI menu and user interaction logic.
"""

from datetime import datetime
from typing import Optional

from src.application.exceptions import TaskNotFoundError, ValidationError
from src.application.use_cases import (
    AddTask, ViewTasks, UpdateTask, MarkComplete, DeleteTask,
    SearchTasks, FilterTasks, SortTasks, CheckDueTasks, HandleRecurrence
)
from src.interface import formatters


def _parse_due_date_input(date_str: str) -> Optional[datetime]:
    """Parse user date input in YYYY-MM-DD or MM/DD/YYYY format.

    Args:
        date_str: User-provided date string

    Returns:
        datetime object or None if parsing fails
    """
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def _parse_due_time_input(time_str: str) -> Optional[datetime]:
    """Parse user time input in HH:MM or HH:MM AM/PM format.

    Args:
        time_str: User-provided time string

    Returns:
        datetime object with time set (date part irrelevant) or None
    """
    for fmt in ("%H:%M", "%I:%M %p", "%I:%M%p"):
        try:
            return datetime.strptime(time_str, fmt)
        except ValueError:
            continue
    return None


def _validate_due_date_not_in_past(due_date: datetime) -> bool:
    """Check if due date is not in the past.

    Args:
        due_date: Date to check

    Returns:
        True if date is today or in the future
    """
    return due_date.date() >= datetime.now().date()


class CLI:
    """Command-line interface for todo application.

    Provides interactive menu-driven interface for all todo operations.
    """

    def __init__(
        self,
        add_task: AddTask,
        view_tasks: ViewTasks,
        update_task: UpdateTask,
        mark_complete: MarkComplete,
        delete_task: DeleteTask,
        search_tasks: SearchTasks,
        filter_tasks: FilterTasks,
        sort_tasks: SortTasks,
        check_due_tasks: Optional[CheckDueTasks] = None,
        handle_recurrence: Optional[HandleRecurrence] = None,
    ):
        """Initialize CLI with injected use cases."""
        self.add_task = add_task
        self.view_tasks = view_tasks
        self.update_task = update_task
        self.mark_complete = mark_complete
        self.delete_task = delete_task
        self.search_tasks = search_tasks
        self.filter_tasks = filter_tasks
        self.sort_tasks = sort_tasks
        self.check_due_tasks = check_due_tasks
        self.handle_recurrence = handle_recurrence
        self._running = False
        self._current_search: Optional[str] = None
        self._current_filters: dict = {}
        self._current_sort: tuple = ("id", False)

    def start(self) -> None:
        """Start the CLI application.

        Displays welcome message, notifications, and enters main menu loop.
        """
        self._running = True
        self._display_welcome()
        self._display_notifications()

        while self._running:
            self._display_menu()
            choice = self._get_menu_choice()

            if choice is not None:
                self._execute_menu_choice(choice)

    def _display_welcome(self) -> None:
        """Display welcome message and data loss warning."""
        print("\n" + "=" * 60)
        print(" " * 15 + "Welcome to CLI Todo App")
        print("=" * 60)
        print()
        print(formatters.format_warning_message(
            "Note: All data is in-memory and will be lost when you exit."
        ))
        print()

    def _display_menu(self) -> None:
        """Display main menu options."""
        print("\nMain Menu:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark as Complete")
        print("6. Search Tasks")
        print("7. Filter Tasks")
        print("8. Sort Tasks")
        print("9. Exit")
        print()

    def _get_menu_choice(self) -> Optional[int]:
        """Get and validate user menu choice.

        Returns:
            Menu choice (1-9) or None if invalid

        Raises:
            No exceptions (invalid input handled internally)
        """
        try:
            choice_str = input("Enter your choice (1-9): ").strip()
            choice = int(choice_str)

            if 1 <= choice <= 9:
                return choice
            else:
                print(formatters.format_error_message(
                    "Invalid choice. Please enter a number between 1 and 9."
                ))
                return None

        except ValueError:
            print(formatters.format_error_message(
                "Invalid input. Please enter a number between 1 and 9."
            ))
            return None
        except (EOFError, KeyboardInterrupt):
            print("\n")
            self._running = False
            return None

    def _execute_menu_choice(self, choice: int) -> None:
        """Execute the selected menu operation.

        Args:
            choice: Menu choice (1-9)
        """
        if choice == 1:
            self._handle_view_tasks()
        elif choice == 2:
            self._handle_add_task()
        elif choice == 3:
            self._handle_update_task()
        elif choice == 4:
            self._handle_delete_task()
        elif choice == 5:
            self._handle_mark_complete()
        elif choice == 6:
            self._handle_search_tasks()
        elif choice == 7:
            self._handle_filter_tasks()
        elif choice == 8:
            self._handle_sort_tasks()
        elif choice == 9:
            self._handle_exit()

    def _handle_view_tasks(self) -> None:
        """Handle View Tasks operation."""
        print("\n" + "=" * 60)
        print(" " * 22 + "=== View Tasks ===")
        print("=" * 60)

        # Display active settings
        active_settings = []
        if self._current_search:
            active_settings.append(f"Search: '{self._current_search}'")
        if self._current_filters:
            filter_strings = []
            for key, value in self._current_filters.items():
                filter_strings.append(f"{key}: {value}")
            if filter_strings:
                active_settings.append(f"Filters: [{', '.join(filter_strings)}]")
        if self._current_sort[0] != "id" or self._current_sort[1]:  # If not default sort
            field, descending = self._current_sort
            order = "desc" if descending else "asc"
            active_settings.append(f"Sort: {field} ({order})")

        if active_settings:
            print("Active: " + " | ".join(active_settings))

        print()

        try:
            # Start with all tasks
            tasks = self.view_tasks.execute()

            # Apply search if active
            if self._current_search:
                tasks = self.search_tasks.execute(keyword=self._current_search)

            # Apply filters if active
            if self._current_filters:
                status = self._current_filters.get('status')
                priority = self._current_filters.get('priority')
                tag = self._current_filters.get('tag')

                tasks = self.filter_tasks.execute(
                    status=status,
                    priority=priority,
                    tag=tag
                )

            # Apply sort if active
            if self._current_sort[0] != "id" or self._current_sort[1]:  # If not default sort
                field, descending = self._current_sort
                tasks = self.sort_tasks.execute(tasks, sort_by=field, descending=descending)

            print(formatters.format_task_list(tasks))

            # Show results summary
            if self._current_search or self._current_filters:
                total_all = len(self.view_tasks.execute())
                print(f"\n{len(tasks)} tasks shown (filtered from {total_all} total)")

        except Exception as e:
            print(formatters.format_error_message(f"Failed to view tasks: {e}"))

        # Show options for clearing filters
        if self._current_search or self._current_filters or self._current_sort[0] != "id" or self._current_sort[1]:
            print("\nOptions:")
            print("1. Clear search/filter/sort settings")
            print("2. Continue viewing with current settings")

            choice = input("\nEnter choice (1 to clear, 2 to continue): ").strip()

            if choice == "1":
                self._current_search = None
                self._current_filters.clear()
                self._current_sort = ("id", False)
                print(formatters.format_success_message("All settings cleared."))

        self._press_enter_to_continue()

    def _handle_add_task(self) -> None:
        """Handle Add Task operation."""
        print("\n" + "=" * 60)
        print(" " * 22 + "=== Add Task ===")
        print("=" * 60)
        print()

        try:
            title = input("Enter title: ").strip()

            if not title:
                print(formatters.format_error_message(
                    "Title cannot be empty. Please provide a valid title."
                ))
                self._press_enter_to_continue()
                return

            description = input("Enter description (optional): ").strip()

            # Get priority
            print("\nPriority Options:")
            print("1. High (H)")
            print("2. Medium (M) - Default")
            print("3. Low (L)")
            priority_input = input("Enter priority (H/M/L or 1-3, default: M): ").strip().upper()

            priority = None
            if priority_input in ['1', 'H', 'HIGH']:
                priority = 'HIGH'
            elif priority_input in ['2', 'M', 'MEDIUM']:
                priority = 'MEDIUM'
            elif priority_input in ['3', 'L', 'LOW']:
                priority = 'LOW'
            # If empty or invalid, it will default to MEDIUM in the domain layer

            # Get tags
            tags_input = input("Enter tags (comma-separated, optional): ").strip()
            tags = []
            if tags_input:
                tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

            # Get due date
            due_date = None
            due_date_input = input("Due date (YYYY-MM-DD or MM/DD/YYYY, optional): ").strip()
            if due_date_input:
                due_date = _parse_due_date_input(due_date_input)
                if due_date is None:
                    print(formatters.format_error_message(
                        "Invalid date format. Use YYYY-MM-DD or MM/DD/YYYY"
                    ))
                    self._press_enter_to_continue()
                    return

                # Get optional time
                due_time_input = input("Due time (HH:MM, optional): ").strip()
                if due_time_input:
                    parsed_time = _parse_due_time_input(due_time_input)
                    if parsed_time is None:
                        print(formatters.format_error_message(
                            "Invalid time format. Use HH:MM or HH:MM AM/PM"
                        ))
                        self._press_enter_to_continue()
                        return
                    due_date = due_date.replace(hour=parsed_time.hour, minute=parsed_time.minute)
            else:
                # No due date - skip time prompt
                pass

            # Get recurrence
            recurrence_type = None
            recurrence_input = input("Recurrence (daily/weekly/monthly, optional): ").strip().lower()
            if recurrence_input:
                if recurrence_input in ['daily', 'weekly', 'monthly']:
                    recurrence_type = recurrence_input
                    if due_date is None:
                        print(formatters.format_error_message(
                            "Recurring tasks must have a due date. Please enter a due date or leave recurrence blank."
                        ))
                        self._press_enter_to_continue()
                        return
                else:
                    print(formatters.format_error_message(
                        "Invalid recurrence. Must be daily, weekly, or monthly."
                    ))
                    self._press_enter_to_continue()
                    return

            # Execute use case
            task = self.add_task.execute(
                title=title, description=description, priority=priority,
                tags=tags, due_date=due_date, recurrence_type=recurrence_type
            )

            print()
            print(formatters.format_success_message(f"Task created successfully! ID: {task.id}"))
            print()
            print("Task Details:")
            print(formatters.format_task_details(task))

        except ValidationError as e:
            print(formatters.format_error_message(e.message))
        except Exception as e:
            print(formatters.format_error_message(f"Failed to add task: {e}"))

        self._press_enter_to_continue()

    def _handle_update_task(self) -> None:
        """Handle Update Task operation."""
        print("\n" + "=" * 60)
        print(" " * 20 + "=== Update Task ===")
        print("=" * 60)
        print()

        try:
            task_id_str = input("Enter task ID: ").strip()

            try:
                task_id = int(task_id_str)
            except ValueError:
                print(formatters.format_error_message(
                    f"Invalid task ID '{task_id_str}'. Please enter a numeric ID."
                ))
                self._press_enter_to_continue()
                return

            print()
            print("Leave empty to keep current value:")
            new_title = input("Enter new title: ").strip()
            new_description = input("Enter new description: ").strip()

            # Check if user wants to update priority or tags
            print("\nCurrent values will be kept if left blank.")
            priority_choice = input("Update priority? (y/n, default: n): ").strip().lower()

            priority = None
            if priority_choice == 'y':
                print("\nPriority Options:")
                print("1. High (H)")
                print("2. Medium (M)")
                print("3. Low (L)")
                priority_input = input("Enter priority (H/M/L or 1-3): ").strip().upper()

                if priority_input in ['1', 'H', 'HIGH']:
                    priority = 'HIGH'
                elif priority_input in ['2', 'M', 'MEDIUM']:
                    priority = 'MEDIUM'
                elif priority_input in ['3', 'L', 'LOW']:
                    priority = 'LOW'

            tags_choice = input("Update tags? (y/n, default: n): ").strip().lower()
            tags = None
            if tags_choice == 'y':
                tags_input = input("Enter new tags (comma-separated): ").strip()
                if tags_input:
                    tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
                else:
                    tags = []

            # Due date update
            update_due = False
            due_date = None
            due_date_choice = input("Update due date? (y/n, default: n): ").strip().lower()
            if due_date_choice == 'y':
                update_due = True
                due_date_input = input("Due date (YYYY-MM-DD or MM/DD/YYYY, Enter to remove): ").strip()
                if due_date_input:
                    due_date = _parse_due_date_input(due_date_input)
                    if due_date is None:
                        print(formatters.format_error_message("Invalid date format."))
                        self._press_enter_to_continue()
                        return
                    due_time_input = input("Due time (HH:MM, optional): ").strip()
                    if due_time_input:
                        parsed_time = _parse_due_time_input(due_time_input)
                        if parsed_time:
                            due_date = due_date.replace(hour=parsed_time.hour, minute=parsed_time.minute)

            # Recurrence update
            update_rec = False
            recurrence_type = None
            rec_choice = input("Update recurrence? (y/n, default: n): ").strip().lower()
            if rec_choice == 'y':
                update_rec = True
                rec_input = input("Recurrence (daily/weekly/monthly, Enter to remove): ").strip().lower()
                if rec_input and rec_input in ['daily', 'weekly', 'monthly']:
                    recurrence_type = rec_input

            # Check if at least one field provided
            has_changes = (new_title or new_description or priority is not None or
                          tags is not None or update_due or update_rec)
            if not has_changes:
                print(formatters.format_error_message(
                    "No changes specified. Please provide at least one field to update."
                ))
                self._press_enter_to_continue()
                return

            # Execute use case
            updated_task = self.update_task.execute(
                task_id=task_id,
                title=new_title if new_title else None,
                description=new_description if new_description else None,
                priority=priority,
                tags=tags,
                due_date=due_date,
                recurrence_type=recurrence_type,
                update_due_date=update_due,
                update_recurrence=update_rec,
            )

            print()
            print(formatters.format_success_message("Task updated successfully!"))
            print()
            print("Updated Task Details:")
            print(formatters.format_task_details(updated_task))

        except TaskNotFoundError as e:
            print(formatters.format_error_message(e.message))
            print("\nTip: Use 'View Tasks' to see all available task IDs.")
        except ValidationError as e:
            print(formatters.format_error_message(e.message))
        except Exception as e:
            print(formatters.format_error_message(f"Failed to update task: {e}"))

        self._press_enter_to_continue()

    def _handle_delete_task(self) -> None:
        """Handle Delete Task operation."""
        print("\n" + "=" * 60)
        print(" " * 20 + "=== Delete Task ===")
        print("=" * 60)
        print()

        try:
            task_id_str = input("Enter task ID to delete: ").strip()

            try:
                task_id = int(task_id_str)
            except ValueError:
                print(formatters.format_error_message(
                    f"Invalid task ID '{task_id_str}'. Please enter a numeric ID."
                ))
                self._press_enter_to_continue()
                return

            # Get task details before deleting (for confirmation)
            tasks = self.view_tasks.execute()
            task_to_delete = next((t for t in tasks if t.id == task_id), None)

            if task_to_delete is None:
                print(formatters.format_error_message(
                    f"Task with ID {task_id} not found. Nothing to delete."
                ))
                print("\nTip: Use 'View Tasks' to see all available task IDs.")
                self._press_enter_to_continue()
                return

            # Execute use case
            success = self.delete_task.execute(task_id=task_id)

            if success:
                print()
                print(formatters.format_success_message("Task deleted successfully!"))
                print()
                print("Deleted Task:")
                print(f"  ID: {task_to_delete.id}")
                print(f"  Title: {task_to_delete.title}")
                print(f"  Description: {task_to_delete.description if task_to_delete.description else '(empty)'}")
                print()
                print(formatters.format_warning_message("This action cannot be undone."))
            else:
                print(formatters.format_error_message(f"Task with ID {task_id} not found."))

        except Exception as e:
            print(formatters.format_error_message(f"Failed to delete task: {e}"))

        self._press_enter_to_continue()

    def _handle_mark_complete(self) -> None:
        """Handle Mark as Complete operation."""
        print("\n" + "=" * 60)
        print(" " * 18 + "=== Mark as Complete ===")
        print("=" * 60)
        print()

        try:
            task_id_str = input("Enter task ID: ").strip()

            try:
                task_id = int(task_id_str)
            except ValueError:
                print(formatters.format_error_message(
                    f"Invalid task ID '{task_id_str}'. Please enter a numeric ID."
                ))
                self._press_enter_to_continue()
                return

            # Execute use case
            updated_task = self.mark_complete.execute(task_id=task_id)

            print()
            print(formatters.format_success_message("Task status updated!"))
            print()
            print("Task Details:")
            print(formatters.format_task_details(updated_task))

            # Handle recurrence if task was marked complete
            if updated_task.completed and self.handle_recurrence:
                new_task = self.handle_recurrence.execute(updated_task)
                if new_task:
                    recurrence_icon = "\U0001f501" if formatters._supports_unicode() else "[R]"
                    print(f"\n{recurrence_icon} Next occurrence created! ID: {new_task.id}")
                    print(f"  Title: {new_task.title}")
                    print(f"  Due Date: {formatters.format_due_date(new_task.due_date)}")

            # Display notifications after completion
            self._display_notifications()

        except TaskNotFoundError as e:
            print(formatters.format_error_message(e.message))
            print("\nTip: Use 'View Tasks' to see all available task IDs.")
        except Exception as e:
            print(formatters.format_error_message(f"Failed to mark task: {e}"))

        self._press_enter_to_continue()

    def _handle_search_tasks(self) -> None:
        """Handle Search Tasks operation."""
        print("\n" + "=" * 60)
        print(" " * 22 + "=== Search Tasks ===")
        print("=" * 60)
        print()

        try:
            keyword = input("Enter search keyword: ").strip()

            if not keyword:
                print(formatters.format_error_message("Search keyword cannot be empty."))
                self._press_enter_to_continue()
                return

            # Execute search use case
            tasks = self.search_tasks.execute(keyword=keyword)

            # Store current search for filtering
            self._current_search = keyword

            print()
            print(formatters.format_success_message(f"Found {len(tasks)} task(s) matching '{keyword}':"))
            print()
            print(formatters.format_task_list(tasks))

            # Show option to clear search
            print("\nOptions:")
            print("1. Clear search and view all tasks")
            print("2. Continue with search results")

            choice = input("\nEnter choice (1 to clear, 2 to continue): ").strip()

            if choice == "1":
                self._current_search = None
                print(formatters.format_success_message("Search cleared."))
            elif choice != "2":
                print("Continuing with search results...")

        except Exception as e:
            print(formatters.format_error_message(f"Failed to search tasks: {e}"))

        self._press_enter_to_continue()

    def _handle_filter_tasks(self) -> None:
        """Handle Filter Tasks operation."""
        print("\n" + "=" * 60)
        print(" " * 22 + "=== Filter Tasks ===")
        print("=" * 60)
        print()

        while True:
            print("\nFilter Options:")
            print("1. Filter by Status")
            print("2. Filter by Priority")
            print("3. Filter by Tag")
            print("4. Clear Filters")
            print("5. Back to Main Menu")

            choice = input("\nEnter your choice (1-5): ").strip()

            if choice == "1":
                # Filter by status
                print("\nStatus Options:")
                print("1. Complete")
                print("2. Incomplete")

                status_choice = input("Enter choice (1-2): ").strip()

                if status_choice == "1":
                    self._current_filters['status'] = 'complete'
                    print(formatters.format_success_message("Filter applied: Complete tasks only"))
                elif status_choice == "2":
                    self._current_filters['status'] = 'incomplete'
                    print(formatters.format_success_message("Filter applied: Incomplete tasks only"))
                else:
                    print(formatters.format_error_message("Invalid choice."))

            elif choice == "2":
                # Filter by priority
                print("\nPriority Options:")
                print("1. High Priority")
                print("2. Medium Priority")
                print("3. Low Priority")

                priority_choice = input("Enter choice (1-3): ").strip()

                if priority_choice == "1":
                    self._current_filters['priority'] = 'HIGH'
                    print(formatters.format_success_message("Filter applied: High priority tasks only"))
                elif priority_choice == "2":
                    self._current_filters['priority'] = 'MEDIUM'
                    print(formatters.format_success_message("Filter applied: Medium priority tasks only"))
                elif priority_choice == "3":
                    self._current_filters['priority'] = 'LOW'
                    print(formatters.format_success_message("Filter applied: Low priority tasks only"))
                else:
                    print(formatters.format_error_message("Invalid choice."))

            elif choice == "3":
                # Filter by tag
                tag = input("Enter tag to filter by: ").strip()

                if tag:
                    self._current_filters['tag'] = tag
                    print(formatters.format_success_message(f"Filter applied: Tasks with tag '{tag}'"))
                else:
                    print(formatters.format_error_message("Tag cannot be empty."))

            elif choice == "4":
                # Clear filters
                self._current_filters.clear()
                print(formatters.format_success_message("All filters cleared"))

            elif choice == "5":
                # Back to main menu
                break
            else:
                print(formatters.format_error_message("Invalid choice. Please enter 1-5."))

        # Show current filters
        if self._current_filters:
            print(f"\nCurrent active filters: {self._current_filters}")
        else:
            print("\nNo active filters.")

        self._press_enter_to_continue()

    def _handle_sort_tasks(self) -> None:
        """Handle Sort Tasks operation."""
        print("\n" + "=" * 60)
        print(" " * 22 + "=== Sort Tasks ===")
        print("=" * 60)
        print()

        while True:
            print("\nSort Options:")
            print("1. Sort by Priority")
            print("2. Sort by Title")
            print("3. Sort by Creation Date")
            print("4. Sort by ID")
            print("5. Sort by Due Date (Overdue first)")
            print("6. Back to Main Menu")

            choice = input("\nEnter your choice (1-6): ").strip()

            if choice == "1":
                order_choice = input("Sort in descending order? (y/n, default: y): ").strip().lower()
                descending = order_choice != 'n'
                self._current_sort = ("priority", descending)
                print(formatters.format_success_message(f"Sort applied: By priority ({'descending' if descending else 'ascending'})"))

            elif choice == "2":
                order_choice = input("Sort in ascending order? (y/n, default: y): ").strip().lower()
                descending = order_choice == 'n'
                self._current_sort = ("title", descending)
                print(formatters.format_success_message(f"Sort applied: By title ({'descending' if descending else 'ascending'})"))

            elif choice == "3":
                order_choice = input("Sort newest first? (y/n, default: y): ").strip().lower()
                descending = order_choice != 'n'
                self._current_sort = ("created_at", descending)
                print(formatters.format_success_message(f"Sort applied: By creation date ({'newest first' if descending else 'oldest first'})"))

            elif choice == "4":
                order_choice = input("Sort in descending order? (y/n, default: n): ").strip().lower()
                descending = order_choice == 'y'
                self._current_sort = ("id", descending)
                print(formatters.format_success_message(f"Sort applied: By ID ({'descending' if descending else 'ascending'})"))

            elif choice == "5":
                self._current_sort = ("due_date", False)
                print(formatters.format_success_message("Sort applied: By due date (overdue first, then earliest, then no date)"))

            elif choice == "6":
                break
            else:
                print(formatters.format_error_message("Invalid choice. Please enter 1-6."))

        # Show current sort
        field, descending = self._current_sort
        print(f"\nCurrent sort: {field} ({'descending' if descending else 'ascending'})")

        self._press_enter_to_continue()

    def _display_notifications(self) -> None:
        """Check for due tasks and display notification banner."""
        if self.check_due_tasks is None:
            return

        try:
            due_tasks = self.check_due_tasks.execute()
            summary = formatters.format_notification_summary(due_tasks)
            if summary:
                print(summary)
                input("\nPress Enter to continue...")
        except Exception:
            pass  # Don't let notification errors break the app

    def _handle_exit(self) -> None:
        """Handle Exit operation."""
        print("\n" + "=" * 60)
        print(" " * 15 + "Thank you for using CLI Todo App!")
        print("=" * 60)
        print()
        print(formatters.format_warning_message(
            "REMINDER: All data is in-memory and has NOT been saved."
        ))
        print("           Your tasks will be lost when this application closes.")
        print()
        print("           In Phase II, we'll add database persistence.")
        print()
        print("Goodbye! 👋" if formatters._supports_unicode() else "Goodbye!")
        print()

        self._running = False

    def _press_enter_to_continue(self) -> None:
        """Prompt user to press Enter before returning to menu."""
        try:
            input("\n[Press Enter to continue]")
        except (EOFError, KeyboardInterrupt):
            print("\n")
            self._running = False
