
"""
Utility functions for Vehicle Analytics Project.
"""

import logging
from pathlib import Path


def setup_logging():
    """Configure application logging."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger("VehicleAnalytics")


def create_output_directory(path):
    """Create output directory if it does not exist."""

    output_path = Path(path)
    output_path.mkdir(parents=True, exist_ok=True)

    print(f"Output directory ready: {output_path}")

    return output_path


def validate_file(file_path):
    """Check whether a file exists."""

    path = Path(file_path)

    if path.exists() and path.is_file():
        print(f"File found: {path}")
        return True

    print(f"File not found: {path}")
    return False


def format_vehicle_count(vehicle_counts):
    """Format vehicle counts for dashboard display."""

    total = sum(vehicle_counts.values())

    return {
        "vehicle_counts": vehicle_counts,
        "total_vehicles": total
    }
