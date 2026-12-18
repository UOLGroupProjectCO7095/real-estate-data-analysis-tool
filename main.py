# ==============================================================================
# File: main.py
# Purpose: Root entry point matching the team's repository layout (python main.py).
# ==============================================================================

"""Main Entry Point - Property Data Source Management (Member 1 - Data Collection)."""

# --- Imports ---
import sys

from src.cli import main

# --- Application Entry Point ---
# Delegate execution to the src.cli entry point and propagate exit status.
if __name__ == "__main__":
    sys.exit(main())
