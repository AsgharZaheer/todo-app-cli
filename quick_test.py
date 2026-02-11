#!/usr/bin/env python3
"""Quick test to verify the CLI has the intermediate features implemented."""

import sys
from pathlib import Path

def test_cli_structure():
    """Test the CLI class structure to ensure intermediate features are implemented."""

    project_dir = Path(__file__).parent
    sys.path.insert(0, str(project_dir))

    try:
        # Import the CLI class
        from src.interface.cli import CLI

        # Check if the CLI has the new methods we added
        cli_methods = [method for method in dir(CLI) if not method.startswith('_')]
        private_methods = [method for method in dir(CLI) if method.startswith('_')]

        print("Checking CLI class structure...")
        print(f"Public methods: {len(cli_methods)}")
        print(f"Private methods: {len(private_methods)}")

        # Check for new handler methods
        required_handlers = [
            '_handle_search_tasks',
            '_handle_filter_tasks',
            '_handle_sort_tasks'
        ]

        missing_handlers = []
        for handler in required_handlers:
            if hasattr(CLI, handler):
                print(f"[OK] Found method: {handler}")
            else:
                print(f"[MISSING] Missing method: {handler}")
                missing_handlers.append(handler)

        # Check if the CLI constructor accepts the new use cases
        import inspect
        sig = inspect.signature(CLI.__init__)
        params = list(sig.parameters.keys())
        print(f"\nCLI.__init__ parameters: {params}")

        # Check for the new use case parameters
        required_params = ['search_tasks', 'filter_tasks', 'sort_tasks']
        missing_params = []
        for param in required_params:
            if param in params:
                print(f"[OK] Found parameter: {param}")
            else:
                print(f"[MISSING] Missing parameter: {param}")
                missing_params.append(param)

        # Check that we can instantiate CLI (though without proper use cases it won't work fully)
        # We'll just check the signature and methods
        print("\nCLI structure validation:")
        if not missing_handlers and not missing_params:
            print("[OK] All required methods and parameters found!")
            return True
        else:
            print("[ERROR] Some required elements are missing")
            return False

    except Exception as e:
        print(f"Error testing CLI structure: {e}")
        return False

def test_main_module():
    """Test that main.py imports correctly with the new use cases."""

    try:
        from src.main import main

        # Test that we can access the use case classes
        from src.application.use_cases import SearchTasks, FilterTasks, SortTasks
        from src.domain.entities import Priority, Task

        print("\nMain module and use cases validation:")
        print("[OK] SearchTasks class exists")
        print("[OK] FilterTasks class exists")
        print("[OK] SortTasks class exists")
        print("[OK] Priority enum exists")
        print("[OK] Task class exists")

        return True
    except ImportError as e:
        print(f"Import error: {e}")
        return False
    except Exception as e:
        print(f"Other error: {e}")
        return False

def test_menu_changes():
    """Test that menu methods reflect the new 9-option menu."""

    try:
        from src.interface.cli import CLI

        # Read the CLI file to check the actual content
        import inspect
        cli_file = inspect.getfile(CLI)

        with open(cli_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for evidence of the 9-option menu
        has_9_options = 'Enter your choice (1-9)' in content
        has_9_range = '1 <= choice <= 9:' in content or '"Invalid choice. Please enter a number between 1 and 9."' in content

        print(f"\nMenu structure validation:")
        print(f"[OK] Contains 'Enter your choice (1-9)': {has_9_options}")
        print(f"[OK] Contains 1-9 validation: {has_9_range}")

        if has_9_options and has_9_range:
            print("[OK] Menu correctly updated to 9 options")
            return True
        else:
            print("[ERROR] Menu may not be correctly updated")
            return False

    except Exception as e:
        print(f"Error testing menu: {e}")
        return False

if __name__ == "__main__":
    print("Testing intermediate features implementation...")
    print("=" * 50)

    test1 = test_cli_structure()
    test2 = test_main_module()
    test3 = test_menu_changes()

    print("\n" + "=" * 50)
    if test1 and test2 and test3:
        print("[OK] All tests passed! Intermediate features are implemented.")
    else:
        print("[ERROR] Some tests failed.")