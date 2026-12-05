"""Simple OpenCV laptop camera test."""

import cv2


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Camera could not be opened.")
        return

    print("Camera started successfully. Press Q to close.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Unable to read camera frame.")
                break

            cv2.imshow("Laptop Camera Test", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
