
import cv2
import numpy as np


def process_mask(mask):
    """
    Cleans the binary cloak detection mask.

    Args:
        mask: Binary mask obtained from cloak_detection.py.

    Returns:
        clean_mask: Refined binary mask.
        smooth_mask: Blurred mask for smoother blending.
    """

    # Step 1: Create a kernel
    kernel = np.ones((5, 5), np.uint8)

    # Step 2: Morphological Opening #removing white noises and adding a edge to keep the size of the object
    opening = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel
    )

    # Step 3: Morphological Closing #filling small holes inside the foreground objects, or small black points on the object
    closing = cv2.morphologyEx(
        opening,
        cv2.MORPH_CLOSE,
        np.ones((9, 9), np.uint8)
    )

    #expanding the detected clock region 
    expanded = cv2.dilate(
        closing,
        np.ones((5, 5), np.uint8),
        iterations=1
    )

    # Step 4: Gaussian Blur
    smooth_mask = cv2.GaussianBlur(
        expanded,
        (7, 7),
        0 #sigmax - automatically calculates the standard deviation based on the kernel size
    )

    # Step 5: Convert back to binary mask
    threshold_val, clean_mask = cv2.threshold(
        smooth_mask,
        127, #127(midpoint)-> anything above 127 to 255 will be white, below will be black
        255,
        cv2.THRESH_BINARY
    )

    return clean_mask, smooth_mask


if __name__ == "__main__":

    from cloak_detection import detect_cloak

    cap = cv2.VideoCapture(1)

    if not cap.isOpened():
        raise RuntimeError("Could not open webcam.")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        # Detect red cloak
        mask = detect_cloak(frame)

        # Process the mask
        clean_mask, smooth_mask = process_mask(mask)

        # Display results
        cv2.imshow("Original Mask", mask)
        cv2.imshow("Clean Mask", clean_mask)
        cv2.imshow("Smooth Mask", smooth_mask)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
