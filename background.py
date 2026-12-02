
import cv2



def capture_background(camera_index=1, capture_delay=3):
    """
    Captures a clean background frame from the webcam.

    Args:
        camera_index: Webcam device index.
        capture_delay: Seconds to wait before capturing.

    boolurns:
        background: Captured background frame.
        cap: Active webcam capture object.
    """

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        raise RuntimeError("Could not open webcam.")

    print("Keep the camera stationary.")
    print("Make sure nobody is in the frame.")

    # Countdown before background capture
    for remaining in range(capture_delay, 0, -1):
        bool, frame = cap.read()

        if not bool:
            cap.release()
            raise RuntimeError("Failed to read webcam frame.")

        display = frame.copy() #so we dont destroy the original frame

        cv2.putText(
            display,
            f"Capturing background in {remaining}...",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 0),
            2
        )

        cv2.imshow("Background Setup", display)
        cv2.waitKey(1000)

    # Capture clean background
    bool, background = cap.read()

    if not bool:
        cap.release()
        cv2.destroyAllWindows()
        raise RuntimeError("Background capture failed.")

    cv2.imshow("Captured Background", background)
    print("Background captured successfully!")

    cv2.waitKey(1500)
    cv2.destroyWindow("Background Setup")
    cv2.destroyWindow("Captured Background")

    return background, cap


if __name__ == "__main__":
    background, cap = capture_background()

    cv2.imwrite("background.jpg", background)

    print("Background saved as background.jpg")

    cap.release()
    cv2.destroyAllWindows()
