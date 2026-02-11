"""Display formatting utilities for CLI Todo App.

This module provides functions to format task data for display in the CLI.
"""

from datetime import datetime, timedelta
from typing import List, Optional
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
    lines.append("┌────┬────┬" + "─" * 27 + "┬" + "─" * 27 + "┬────────┬─────────────┬────────────┐")

    # Header
    lines.append("│ ID │ Pri│ Title                     │ Description               │ Tags   │ Status      │ Due        │")

    # Header separator
    lines.append("├────┼────┼" + "─" * 27 + "┼" + "─" * 27 + "┼────────┼─────────────┼────────────┤")

    # Task rows
    for task in sorted_tasks:
        id_str = f"{task.id:>2}"
        pri_str = format_priority(task.priority)

        # Add recurrence indicator to title if recurring
        recurrence_indicator = ""
        if task.recurrence_type:
            recurrence_indicator = " \U0001f501" if _supports_unicode() else " [R]"
        title_display = task.title + recurrence_indicator
        title_str = _truncate_string(title_display, 25)

        desc_str = _truncate_string(task.description if task.description else "", 25)
        tags_str = _truncate_string(format_tags(task.tags, max_display=3), 8)
        status_str = "✓" if task.completed else "○"
        due_str = _truncate_string(format_due_date(task.due_date), 10) if task.due_date else "(no date)"

        lines.append(
            f"│ {id_str} │{pri_str} │ {title_str:<25} │ {desc_str:<25} │ {tags_str:<6} │ {status_str:^11} │ {due_str:<10} │"
        )

    # Bottom border
    lines.append("└────┴────┴" + "─" * 27 + "┴" + "─" * 27 + "┴────────┴─────────────┴────────────┘")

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
    """Format list of tasks using ASCII characters only with priority, tags, and due date.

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
    header = "ID  | Pri| Title                       | Description                 | Tags   | Status      | Due"
    lines.append(header)
    lines.append("-" * len(header))

    # Task rows
    for task in sorted_tasks:
        id_str = f"{task.id:<3}"
        pri_str = format_priority(task.priority)

        recurrence_indicator = " [R]" if task.recurrence_type else ""
        title_display = task.title + recurrence_indicator
        title_str = _truncate_string(title_display, 27)

        desc_str = _truncate_string(task.description if task.description else "", 27)
        tags_str = _truncate_string(format_tags(task.tags, max_display=3), 8)
        status_str = "[X]" if task.completed else "[ ]"
        due_str = _truncate_string(format_due_date(task.due_date), 10) if task.due_date else "(no date)"

        lines.append(f"{id_str} |{pri_str} | {title_str:<27} | {desc_str:<27} | {tags_str:<6} | {status_str:^11} | {due_str}")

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

    due_date_formatted = format_due_date(task.due_date) if task.due_date else "(none)"
    recurrence_formatted = format_recurrence(task.recurrence_type) if task.recurrence_type else "(none)"

    lines = [
        f"  ID: {task.id}",
        f"  Title: {task.title}",
        f"  Description: {task.description if task.description else '(empty)'}",
        f"  Priority: {task.priority.name} {priority_formatted}",
        f"  Tags: {tags_formatted if tags_formatted else '(none)'}",
        f"  Due Date: {due_date_formatted}",
        f"  Recurrence: {recurrence_formatted}",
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


def format_due_date(due_date: Optional[datetime]) -> str:
    """Format due date for display.

    Args:
        due_date: Task due date (datetime or None)

    Returns:
        Human-readable due date string
    """
    if due_date is None:
        return ""

    now = datetime.now()
    today = now.date()
    tomorrow = (now + timedelta(days=1)).date()
    due_date_date = due_date.date()

    has_time = due_date.hour != 0 or due_date.minute != 0

    # Check if overdue
    if has_time:
        is_overdue = due_date < now
    else:
        is_overdue = due_date_date < today

    if is_overdue:
        if _supports_unicode():
            return f"OVERDUE: {due_date.strftime('%b %-d') if hasattr(due_date, 'strftime') else str(due_date_date)}"
        return f"OVERDUE: {_format_date_short(due_date)}"

    if due_date_date == today:
        if has_time:
            return f"Today, {due_date.strftime('%I:%M %p').lstrip('0')}"
        return "Today"

    if due_date_date == tomorrow:
        if has_time:
            return f"Tomorrow, {due_date.strftime('%I:%M %p').lstrip('0')}"
        return "Tomorrow"

    # Future date
    if has_time:
        return f"{_format_date_short(due_date)}, {due_date.strftime('%I:%M %p').lstrip('0')}"
    return _format_date_short(due_date)


def _format_date_short(dt: datetime) -> str:
    """Format datetime as short date string (e.g., 'Feb 15').

    Args:
        dt: Datetime to format

    Returns:
        Short date string
    """
    if dt.year != datetime.now().year:
        return dt.strftime('%b %d, %Y').replace(' 0', ' ')
    return dt.strftime('%b %d').replace(' 0', ' ')


def format_recurrence(recurrence_type: Optional[str]) -> str:
    """Format recurrence type for display.

    Args:
        recurrence_type: Recurrence type string or None

    Returns:
        Display string with icon
    """
    if recurrence_type is None:
        return ""

    labels = {
        "daily": "Daily",
        "weekly": "Weekly",
        "monthly": "Monthly",
    }
    label = labels.get(recurrence_type, recurrence_type)

    if _supports_unicode():
        return f"\U0001f501 {label}"
    return f"[R] {label}"


def format_notification_summary(due_tasks) -> str:
    """Format notification summary for due tasks.

    Args:
        due_tasks: DueTasksResult with categorized tasks

    Returns:
        Multi-line notification block string
    """
    lines = []
    has_items = (len(due_tasks.overdue) > 0 or len(due_tasks.due_today) > 0 or
                 len(due_tasks.due_tomorrow) > 0)

    if not has_items:
        return ""

    separator = "=" * 50
    lines.append("")
    lines.append(separator)
    if _supports_unicode():
        lines.append("           \U0001f4c5 TASK REMINDERS")
    else:
        lines.append("           TASK REMINDERS")
    lines.append(separator)

    if due_tasks.overdue:
        if _supports_unicode():
            lines.append(f"\U0001f6a8 OVERDUE: {len(due_tasks.overdue)} task(s)")
        else:
            lines.append(f"[!] OVERDUE: {len(due_tasks.overdue)} task(s)")
        for task in due_tasks.overdue[:5]:
            lines.append(f"   \u2022 {task.title}")

    if due_tasks.due_today:
        if _supports_unicode():
            lines.append(f"\U0001f4c5 DUE TODAY: {len(due_tasks.due_today)} task(s)")
        else:
            lines.append(f"[*] DUE TODAY: {len(due_tasks.due_today)} task(s)")
        for task in due_tasks.due_today[:5]:
            lines.append(f"   \u2022 {task.title}")

    if due_tasks.due_tomorrow:
        if _supports_unicode():
            lines.append(f"\u23f0 DUE TOMORROW: {len(due_tasks.due_tomorrow)} task(s)")
        else:
            lines.append(f"[-] DUE TOMORROW: {len(due_tasks.due_tomorrow)} task(s)")

    lines.append(separator)

    return "\n".join(lines)


def format_notification_details(due_tasks) -> str:
    """Format detailed notification information.

    Args:
        due_tasks: DueTasksResult with categorized tasks

    Returns:
        Detailed notification string listing individual tasks
    """
    lines = []

    if due_tasks.overdue:
        lines.append("\nOverdue Tasks:")
        for task in due_tasks.overdue:
            lines.append(f"  - [{task.id}] {task.title} (due: {format_due_date(task.due_date)})")

    if due_tasks.due_today:
        lines.append("\nDue Today:")
        for task in due_tasks.due_today:
            lines.append(f"  - [{task.id}] {task.title}")

    if due_tasks.due_tomorrow:
        lines.append("\nDue Tomorrow:")
        for task in due_tasks.due_tomorrow:
            lines.append(f"  - [{task.id}] {task.title}")

    return "\n".join(lines)