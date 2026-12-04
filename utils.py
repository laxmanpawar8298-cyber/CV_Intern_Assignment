
"""Utility functions for the project."""

import os


def create_output_directory(path):
    """Create output directory if it does not exist."""
    os.makedirs(path, exist_ok=True)
    print(f"Output directory ready: {path}")
