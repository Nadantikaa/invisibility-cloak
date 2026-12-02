
import cv2

from background import capture_background
from cloak_detection import detect_cloak
from mask_processing import process_mask
from invisibility import apply_invisibility


def main():

    # Step 1: Capture clean background
    background, cap = capture_background()

    print("Wear your red cloak now!")
    print("Press Q to exit.")

    while True:

        # Step 2: Read live webcam frame
        ret, frame = cap.read()

        if not ret:
            print("Failed to capture frame.")
            break

        # Step 3: Detect red cloak
        mask = detect_cloak(frame)

        # Step 4: Clean and smooth mask
        clean_mask, smooth_mask = process_mask(mask)

        # Step 5: Apply invisibility effect
        result = apply_invisibility(
            background,
            frame,
            smooth_mask
        )

        # Step 6: Display output
        cv2.imshow("Invisibility Cloak", result)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Step 7: Release resources
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
