
import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera could not be opened")
else:
    print("Camera started successfully!")
    print("Press Q to close camera")

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Laptop Camera Test", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()

