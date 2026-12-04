
"""DeepStream pipeline initialization."""

def check_deepstream_environment():
    """Check DeepStream Python bindings."""

    try:
        import gi
        import pyds

        print("GStreamer Python bindings are available.")
        print("NVIDIA DeepStream bindings are available.")

        return True

    except ImportError as error:
        print("DeepStream environment is not configured.")
        print("Details:", error)

        return False


def run_pipeline():
    """Start the DeepStream pipeline."""

    if not check_deepstream_environment():
        raise RuntimeError(
            "Please configure NVIDIA DeepStream first."
        )

    print("DeepStream environment check completed.")
