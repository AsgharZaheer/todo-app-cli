"""Display formatting utilities for CLI Todo App.

This module provides functions to format task data for display in the CLI.
"""

from typing import List
import sys

from src.domain.entities import Task, Priority


def format_task_list(tasks: List[Task], use_unicode: bool = True) -> str:
    """Format list of tasks as a table for CLI display with priority and tags.

    Args:
        tasks: List of Task entities to format
        use_unicode: Whether to use Unicode characters (✓/○) or ASCII ([X]/[ ])

    Returns:
        Formatted string representing task table

    Examples:
        >>> tasks = [Task(id=1, title="Buy milk", description="2% milk", completed=False)]
        >>> print(format_task_list(tasks))
        ┌────┬────┬─────────────┬─────────────┬────────┬─────────────┬────────┐
        │ ID │ Pri│ Title       │ Description │ Tags   │ Status      │ Created│
        ├────┼────┼─────────────┼─────────────┼────────┼─────────────┼────────┤
        │  1 │[M] │ Buy milk    │ 2% milk     │        │ ○           │ 02-08  │
        └────┴────┴─────────────┴─────────────┴────────┴─────────────┴────────┘
    """
    if not tasks:
        return "No tasks found. Use 'Add Task' to create your first task."

    # Determine if terminal supports Unicode
    if not use_unicode or not _supports_unicode():
        return _format_task_list_ascii_extended(tasks)

    # Sort tasks by ID
    sorted_tasks = sorted(tasks, key=lambda t: t.id)

    # Build table
    lines = []

    # Top border
    lines.append("┌────┬────┬" + "─" * 27 + "┬" + "─" * 27 + "┬────────┬─────────────┬────────┐")

    # Header
    lines.append("│ ID │ Pri│ Title                     │ Description               │ Tags   │ Status      │ Created│")

    # Header separator
    lines.append("├────┼────┼" + "─" * 27 + "┼" + "─" * 27 + "┼────────┼─────────────┼────────┤")

    # Task rows
    for task in sorted_tasks:
        id_str = f"{task.id:>2}"
        pri_str = format_priority(task.priority)
        title_str = _truncate_string(task.title, 25)
        desc_str = _truncate_string(task.description if task.description else "", 25)
        tags_str = _truncate_string(format_tags(task.tags, max_display=3), 8)
        status_str = "✓" if task.completed else "○"
        created_str = task.created_at.strftime('%m-%d')

        lines.append(
            f"│ {id_str} │{pri_str} │ {title_str:<25} │ {desc_str:<25} │ {tags_str:<6} │ {status_str:^11} │ {created_str}  │"
        )

    # Bottom border
    lines.append("└────┴────┴" + "─" * 27 + "┴" + "─" * 27 + "┴────────┴─────────────┴────────┘")

    # Legend
    lines.append("")
    lines.append("Legend: [H]=High [M]=Medium [L]=Low | ✓=Complete ○=Incomplete")

    return "\n".join(lines)


def _format_task_list_ascii(tasks: List[Task]) -> str:
    """Format list of tasks using ASCII characters only.

    Args:
        tasks: List of Task entities to format

    Returns:
        Formatted string representing task table (ASCII-only)
    """
    if not tasks:
        return "No tasks found. Use 'Add Task' to create your first task."

    # Sort tasks by ID
    sorted_tasks = sorted(tasks, key=lambda t: t.id)

    # Build table
    lines = []

    # Header
    lines.append("ID  | Title                       | Description                 | Status")
    lines.append("----|-----------------------------|-----------------------------|--------")

    # Task rows
    for task in sorted_tasks:
        id_str = f"{task.id:<3}"
        title_str = _truncate_string(task.title, 27)
        desc_str = _truncate_string(task.description if task.description else "", 27)
        status_str = "[X]" if task.completed else "[ ]"

        lines.append(f"{id_str} | {title_str:<27} | {desc_str:<27} | {status_str}")

    # Legend
    lines.append("")
    lines.append("Legend: [X] = Complete | [ ] = Incomplete")

    return "\n".join(lines)


def _format_task_list_ascii_extended(tasks: List[Task]) -> str:
    """Format list of tasks using ASCII characters only with priority and tags.

    Args:
        tasks: List of Task entities to format

    Returns:
        Formatted string representing task table (ASCII-only)
    """
    if not tasks:
        return "No tasks found. Use 'Add Task' to create your first task."

    # Sort tasks by ID
    sorted_tasks = sorted(tasks, key=lambda t: t.id)

    # Build table
    lines = []

    # Header
    header = "ID  | Pri| Title                       | Description                 | Tags   | Status      | Created"
    lines.append(header)
    lines.append("-" * len(header))

    # Task rows
    for task in sorted_tasks:
        id_str = f"{task.id:<3}"
        pri_str = format_priority(task.priority)
        title_str = _truncate_string(task.title, 27)
        desc_str = _truncate_string(task.description if task.description else "", 27)
        tags_str = _truncate_string(format_tags(task.tags, max_display=3), 8)
        status_str = "[X]" if task.completed else "[ ]"
        created_str = task.created_at.strftime('%m-%d')

        lines.append(f"{id_str} |{pri_str} | {title_str:<27} | {desc_str:<27} | {tags_str:<6} | {status_str:^11} | {created_str}")

    # Legend
    lines.append("")
    lines.append("Legend: [H]=High [M]=Medium [L]=Low | [X]=Complete [ ]=Incomplete")

    return "\n".join(lines)


def format_task_details(task: Task, use_unicode: bool = True) -> str:
    """Format detailed task information for display including all fields.

    Args:
        task: Task entity to format
        use_unicode: Whether to use Unicode characters

    Returns:
        Formatted string with task details
    """
    status_symbol = "✓" if task.completed else "○"
    if not use_unicode or not _supports_unicode():
        status_symbol = "[X]" if task.completed else "[ ]"

    status_text = "Complete" if task.completed else "Incomplete"

    priority_formatted = format_priority(task.priority)
    tags_formatted = format_tags(task.tags)

    lines = [
        f"  ID: {task.id}",
        f"  Title: {task.title}",
        f"  Description: {task.description if task.description else '(empty)'}",
        f"  Priority: {task.priority.name} {priority_formatted}",
        f"  Tags: {tags_formatted if tags_formatted else '(none)'}",
        f"  Status: {status_text} {status_symbol}",
        f"  Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}",
        f"  Updated: {task.updated_at.strftime('%Y-%m-%d %H:%M:%S')}",
    ]

    return "\n".join(lines)


def _truncate_string(text: str, max_length: int) -> str:
    """Truncate string to max length, adding ellipsis if needed.

    Args:
        text: String to truncate
        max_length: Maximum length (including ellipsis)

    Returns:
        Truncated string
    """
    if len(text) <= max_length:
        return text

    if max_length <= 3:
        return text[:max_length]

    return text[:max_length - 3] + "..."


def _supports_unicode() -> bool:
    """Check if the terminal supports Unicode characters.

    Returns:
        True if Unicode is supported, False otherwise
    """
    try:
        encoding = sys.stdout.encoding
        if encoding is None:
            return False

        # Try to encode Unicode characters
        "✓○".encode(encoding)
        return True
    except (UnicodeEncodeError, LookupError, AttributeError):
        return False


def format_success_message(message: str) -> str:
    """Format success message with indicator.

    Args:
        message: Success message text

    Returns:
        Formatted success message
    """
    if _supports_unicode():
        return f"✓ {message}"
    return f"[OK] {message}"


def format_priority(priority: Priority) -> str:
    """Format priority level for display.

    Args:
        priority: Priority enum value

    Returns:
        Formatted priority string (e.g., [H], [M], [L])

    Examples:
        >>> format_priority(Priority.HIGH)
        '[H]'
        >>> format_priority(Priority.MEDIUM)
        '[M]'
    """
    if priority == Priority.HIGH:
        return "[H]"
    elif priority == Priority.MEDIUM:
        return "[M]"
    elif priority == Priority.LOW:
        return "[L]"
    else:
        return "[M]"  # Default to medium if unknown


def format_tags(tags: List[str], max_display: int = 3) -> str:
    """Format tags list for display.

    Args:
        tags: List of tags
        max_display: Maximum number of tags to display

    Returns:
        Formatted tags string (e.g., [tag1] [tag2] [...])
    """
    if not tags:
        return ""

    # Limit display to max_display tags
    display_tags = tags[:max_display]
    formatted = " ".join([f"[{tag}]" for tag in display_tags])

    # Add "..." if there are more tags than we're displaying
    if len(tags) > max_display:
        formatted += " [...]"

    return formatted


def format_error_message(message: str) -> str:
    """Format error message with indicator.

    Args:
        message: Error message text

    Returns:
        Formatted error message
    """
    if _supports_unicode():
        return f"❌ Error: {message}"
    return f"[ERROR] {message}"


def format_warning_message(message: str) -> str:
    """Format warning message with indicator.

    Args:
        message: Warning message text

    Returns:
        Formatted warning message
    """
    if _supports_unicode():
        return f"⚠️  {message}"
    return f"[WARNING] {message}"