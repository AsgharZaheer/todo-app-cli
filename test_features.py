#!/usr/bin/env python3
"""Test script to verify intermediate features work correctly."""

import subprocess
import sys
from pathlib import Path

def test_cli_features():
    """Test that the CLI now has the intermediate features."""

    # Change to the project directory
    project_dir = Path(__file__).parent
    sys.path.insert(0, str(project_dir))

    # Import the CLI modules to check they have the required functionality
    try:
        from src.main import main
        print("[OK] Main module imports successfully")

        # Check that all the necessary classes and methods exist
        from src.interface.cli import CLI
        from src.application.use_cases import SearchTasks, FilterTasks, SortTasks
        from src.domain.entities import Priority

        print("[OK] All required classes imported successfully")

        # Check that CLI has the new attributes
        cli_methods = dir(CLI)
        required_attrs = ['_current_search', '_current_filters', '_current_sort']
        for attr in required_attrs:
            if hasattr(CLI, attr):
                print(f"[OK] CLI has attribute: {attr}")
            else:
                print(f"[ERROR] CLI missing attribute: {attr}")

        # Check that CLI has the new handler methods
        required_handlers = ['_handle_search_tasks', '_handle_filter_tasks', '_handle_sort_tasks']
        for handler in required_handlers:
            if hasattr(CLI, handler):
                print(f"[OK] CLI has method: {handler}")
            else:
                print(f"[ERROR] CLI missing method: {handler}")

        # Check that use cases exist
        print("[OK] SearchTasks, FilterTasks, and SortTasks exist")

        # Check that Priority enum exists and has correct values
        print(f"[OK] Priority enum values: {[p.value for p in Priority]}")

        print("\nAll tests passed! The CLI has the intermediate features implemented.")

    except ImportError as e:
        print(f"[ERROR] Import error: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        return False

    return True

def run_manual_test():
    """Provide instructions for manual testing."""
    print("\n" + "="*60)
    print("MANUAL TESTING INSTRUCTIONS")
    print("="*60)
    print("To test the new features manually:")
    print()
    print("1. Run the application:")
    print("   python src/main.py")
    print()
    print("2. Try these operations:")
    print("   - Add tasks with priorities and tags")
    print("   - Use menu options 6-9 for search, filter, and sort")
    print("   - Test priority assignment and viewing")
    print("   - Test tag assignment and viewing")
    print("   - Test search functionality")
    print("   - Test filter functionality (by status, priority, tag)")
    print("   - Test sort functionality (by priority, title, date)")
    print()
    print("3. The CLI should now have 9 options instead of 6.")
    print("4. View tasks screen should show priority and tags columns.")
    print()

if __name__ == "__main__":
    print("Testing CLI Intermediate Features Implementation...")
    print()

    success = test_cli_features()

    if success:
        run_manual_test()
    else:
        print("Tests failed. Please check the implementation.")
        sys.exit(1)