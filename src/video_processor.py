"""
Video Processing Module.
Reads video frames for vehicle detection.
"""


class VideoProcessor:
    """Handle video input and frame processing."""

    def __init__(self, video_source):
        self.video_source = str(video_source)
        self.capture = None
        self.cv2 = None

    def open_video(self):
        """Open the input video."""

        try:
            import cv2
        except ImportError as error:
            raise ImportError(
                "OpenCV is missing. Install it using: pip install opencv-python"
            ) from error

        self.cv2 = cv2
        self.capture = cv2.VideoCapture(self.video_source)

        if not self.capture.isOpened():
            self.capture.release()
            self.capture = None
            raise RuntimeError(
                f"Unable to open video: {self.video_source}"
            )

        print("Video opened successfully.")

    def get_video_info(self):
        """Return video properties."""

        if self.capture is None:
            raise RuntimeError("Open the video first.")

        return {
            "width": int(
                self.capture.get(self.cv2.CAP_PROP_FRAME_WIDTH)
            ),
            "height": int(
                self.capture.get(self.cv2.CAP_PROP_FRAME_HEIGHT)
            ),
            "fps": self.capture.get(self.cv2.CAP_PROP_FPS),
            "total_frames": int(
                self.capture.get(self.cv2.CAP_PROP_FRAME_COUNT)
            )
        }

    def read_frame(self):
        """Read the next video frame."""

        if self.capture is None:
            raise RuntimeError("Open the video first.")

        success, frame = self.capture.read()

        if not success:
            return None

        return frame

    def release(self):
        """Release video resources."""

        if self.capture is not None:
            self.capture.release()
            self.capture = None
            print("Video resources released.")