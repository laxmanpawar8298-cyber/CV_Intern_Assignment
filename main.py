
"""Main entry point of the application."""

from src.config import OUTPUT_DIR
from src.utils import create_output_directory
from src.pipeline import run_pipeline


def main():
    """Start the application."""

    print("=" * 45)
    print("CV INTERN ASSIGNMENT")
    print("NVIDIA DEEPSTREAM VIDEO ANALYTICS")
    print("=" * 45)

    create_output_directory(OUTPUT_DIR)

    run_pipeline()


if __name__ == "__main__":
    main()
