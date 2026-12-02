
import cv2
import numpy as np


def apply_invisibility(background, frame, smooth_mask):
    """
    Replaces the detected cloak region with the captured background.

    Args:
        background: Previously captured clean background.
        frame: Current live webcam frame.
        smooth_mask: Processed cloak mask.

    Returns:
        output: Final invisibility effect frame.
    """

    # Step 1: Ensure background matches live frame dimensions
    if background.shape != frame.shape:
        background = cv2.resize(
            background,
            (frame.shape[1], frame.shape[0])
        )

    # Step 2: Normalize mask values between 0 and 1
    alpha = smooth_mask.astype(np.float32) / 255.0

    # Step 3: Expand mask dimensions to match colour image
    alpha = np.expand_dims(alpha, axis=2) #inseart a new dim at index 2 color index 

    # Step 4: Blend background and live frame
    output = (
        background.astype(np.float32) * alpha +
        frame.astype(np.float32) * (1 - alpha)
    )

    # Step 5: Convert result back to uint8
    output = np.clip(output, 0, 255).astype(np.uint8)

    return output
