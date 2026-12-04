
"""
Main entry point for Vehicle Analytics Project.
"""

from src.config import OUTPUT_DIR, VIDEO_SOURCE
from src.utils import create_output_directory
from src.pipeline import run_pipeline


def main():
    """Execute the vehicle analytics application."""

    print("=" * 50)
    print("ELANSOL TECHNOLOGIES")
    print("VEHICLE DETECTION AND ANALYTICS SYSTEM")
    print("=" * 50)

    # Create output directory
    create_output_directory(OUTPUT_DIR)

    # Start video processing pipeline
    run_pipeline(VIDEO_SOURCE)

    print("=" * 50)
    print("APPLICATION EXECUTION COMPLETED")
    print("=" * 50)


if __name__ == "__main__":
    main()
