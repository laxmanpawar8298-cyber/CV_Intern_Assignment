
"""
DeepStream Application Launcher.
"""

from src.config import (
    VIDEO_SOURCE,
    DEEPSTREAM_INFER_CONFIG,
    DEEPSTREAM_TRACKER_CONFIG,
    DEEPSTREAM_TRACKER_LIB
)

from src.deepstream_pipeline import DeepStreamPipeline


def main():
    """Launch the NVIDIA DeepStream application."""

    print("=" * 50)
    print("ELANSOL TECHNOLOGIES")
    print("DEEPSTREAM VEHICLE ANALYTICS")
    print("=" * 50)

    pipeline = DeepStreamPipeline(
        video_source=VIDEO_SOURCE,
        infer_config=DEEPSTREAM_INFER_CONFIG,
        tracker_config=DEEPSTREAM_TRACKER_CONFIG,
        tracker_lib=DEEPSTREAM_TRACKER_LIB
    )

    try:
        pipeline.run()

    except Exception as error:
        print("DeepStream application error:", error)


if __name__ == "__main__":
    main()
