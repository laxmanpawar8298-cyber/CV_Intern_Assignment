"""
Vehicle Detection and Analytics Pipeline.
Connects video processing, detection, tracking and analytics.
"""

from src.video_processor import VideoProcessor
from src.vehicle_detection import VehicleDetector
from src.tracker import VehicleTracker
from src.analytics import VehicleAnalytics
from src.config import VIDEO_SOURCE, MODEL_PATH


def run_pipeline(video_source=VIDEO_SOURCE):
    """Run the complete vehicle analytics pipeline."""

    print("=" * 50)
    print("VEHICLE ANALYTICS PIPELINE")
    print("=" * 50)

    model_path = MODEL_PATH

    video = VideoProcessor(video_source)
    detector = VehicleDetector(model_path)
    tracker = VehicleTracker()
    analytics = VehicleAnalytics()

    try:
        # Load vehicle detection model
        detector.load_model()

        # Open input video
        video.open_video()

        print("Video information:", video.get_video_info())
        print("Processing started...")

        while True:
            frame = video.read_frame()

            if frame is None:
                break

            # Detect vehicles
            detections = detector.detect_vehicles(frame)

            # Track detected vehicles
            tracked_detections = tracker.update_tracks(detections)

            # Update vehicle analytics
            analytics.update_counts(tracked_detections)
            analytics.save_statistics()

        # Display final statistics
        statistics = analytics.get_statistics()

        print("\n========== FINAL ANALYTICS ==========")
        print("Total Vehicles:", statistics["total_vehicles"])

        for vehicle, count in statistics["vehicle_counts"].items():
            print(f"{vehicle}: {count}")

        print("=====================================")

    except (ImportError, FileNotFoundError, RuntimeError) as error:
        print(f"Pipeline could not run: {error}")

    finally:
        video.release()
        print("Pipeline execution finished.")