
import cv2
import numpy as np


def detect_cloak(frame):
    """
    Detects the red cloak in a live webcam frame using HSV colour segmentation.

    Args:
        frame: Input webcam frame in BGR format.

    Returns:
        mask: Binary mask identifying the red cloak.
    """

    # Step 1: Convert BGR image to HSV #hue = color sat = intensity 
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Step 2: Define HSV ranges(0=179) for red 
    #red appears at the start and end of the hue spectrum, so we need two ranges
    lower_red1 = np.array([0, 150, 70]) #hue, saturation, value
    #Our lower threshold is 120, so we ignore pale or dull red shades.
    #Our lower threshold is 70, so we ignore very dark pixels.
    upper_red1 = np.array([10, 255, 255]) 

    lower_red2 = np.array([170, 150, 70])
    upper_red2 = np.array([180, 255, 255])

    # Step 3: Detect red pixels in both ranges
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2) #returns a binary mask where in range(red) pixels are white (255) and others are black (0)

    # Step 4: Combine both masks
    mask = mask1 | mask2 #bitwise OR

    return mask


if __name__ == "__main__":

    cap = cv2.VideoCapture(1) 

    if not cap.isOpened():
        raise RuntimeError("Could not open webcam.")

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Failed to capture frame.")
            break

        # Detect the cloak
        mask = detect_cloak(frame)

        # Display original frame and mask
        cv2.imshow("Live Webcam", frame)
        cv2.imshow("Cloak Detection Mask", mask)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
