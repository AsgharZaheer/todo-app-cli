"""Custom exceptions for CLI Todo App application layer.

This module defines application-specific exceptions for error handling.
"""


class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID cannot be found.

    Attributes:
        task_id: The ID of the task that was not found
        message: Error message
    """

    def __init__(self, task_id: int):
        """Initialize TaskNotFoundError.

        Args:
            task_id: The ID of the task that was not found
        """
        self.task_id = task_id
        self.message = f"Task with ID {task_id} not found"
        super().__init__(self.message)


class ValidationError(Exception):
    """Raised when input validation fails.

    This exception wraps domain validation errors and provides a consistent
    interface for the application layer to handle validation failures.

    Attributes:
        field: The field that failed validation
        message: Error message describing the validation failure
    """

    def __init__(self, field: str, message: str):
        """Initialize ValidationError.

        Args:
            field: The field that failed validation (e.g., "title", "description")
            message: Error message describing the validation failure
        """
        self.field = field
        self.message = message
        super().__init__(f"Validation error for '{field}': {message}")


class InvalidOperationError(Exception):
    """Raised when an operation cannot be performed.

    Examples:
    - Attempting to update a task with no fields provided
    - Performing an operation on an empty task list

    Attributes:
        operation: The operation that failed
        message: Error message
    """

    def __init__(self, operation: str, message: str):
        """Initialize InvalidOperationError.

        Args:
            operation: The operation that failed (e.g., "update", "delete")
            message: Error message describing why the operation failed
        """
        self.operation = operation
        self.message = message
        super().__init__(f"Invalid operation '{operation}': {message}")
