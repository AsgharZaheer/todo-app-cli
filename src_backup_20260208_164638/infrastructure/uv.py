"""UV (User Variables) - Simple in-memory state management.

This module provides a simple key-value store for in-memory application state.
It simulates the UV (User Variables) library as specified in the project constitution.

Note: This is a lightweight implementation for Phase I. In Phase II, this will be
replaced with actual database persistence.
"""

from typing import Any, Dict

# Global in-memory storage for the application session
_storage: Dict[str, Any] = {}


def set(key: str, value: Any) -> None:
    """Store a value in UV storage.

    Args:
        key: Storage key
        value: Value to store (can be any type)
    """
    global _storage
    _storage[key] = value


def get(key: str, default: Any = None) -> Any:
    """Retrieve a value from UV storage.

    Args:
        key: Storage key
        default: Default value if key not found (default: None)

    Returns:
        Stored value or default if key doesn't exist
    """
    global _storage
    return _storage.get(key, default)


def delete(key: str) -> bool:
    """Delete a key from UV storage.

    Args:
        key: Storage key to delete

    Returns:
        True if key was deleted, False if key didn't exist
    """
    global _storage
    if key in _storage:
        del _storage[key]
        return True
    return False


def clear() -> None:
    """Clear all data from UV storage.

    Useful for testing and resetting application state.
    """
    global _storage
    _storage = {}


def exists(key: str) -> bool:
    """Check if a key exists in UV storage.

    Args:
        key: Storage key to check

    Returns:
        True if key exists, False otherwise
    """
    global _storage
    return key in _storage


def keys() -> list:
    """Get all keys in UV storage.

    Returns:
        List of all storage keys
    """
    global _storage
    return list(_storage.keys())


def init() -> None:
    """Initialize UV storage.

    This function exists for API compatibility but is not required
    since storage is initialized automatically.
    """
    pass  # Storage is already initialized as global variable
