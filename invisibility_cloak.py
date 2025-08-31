import cv2
import numpy as np
import time

# --- SETTINGS ---
CAM_INDEX = 0   # 0 = default webcam, change if not working
# Define HSV ranges for RED color (tweak if your cloth is another color)
LOWER_RED1 = np.array([0, 120, 70])
UPPER_RED1 = np.array([10, 255, 255])
LOWER_RED2 = np.array([170, 120, 70])
UPPER_RED2 = np.array([180, 255, 255])

# --- CAPTURE BACKGROUND ---
cap = cv2.VideoCapture(CAM_INDEX)
if not cap.isOpened():
    print("❌ Could not access camera. Try changing CAM_INDEX.")
    exit()

print("📸 Capturing background... please move out of frame")
time.sleep(2)

# Capture multiple frames to get a clean background
for i in range(60):
    ret, bg = cap.read()
    if not ret:
        continue
    bg = cv2.flip(bg, 1)   # mirror image

print("✅ Background captured successfully!")

# --- MAIN LOOP ---
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # mirror view
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Create mask for detecting red cloak
    mask1 = cv2.inRange(hsv, LOWER_RED1, UPPER_RED1)
    mask2 = cv2.inRange(hsv, LOWER_RED2, UPPER_RED2)
    mask = mask1 + mask2

    # Remove noise
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3,3), np.uint8), iterations=2)
    mask = cv2.dilate(mask, np.ones((3,3), np.uint8), iterations=1)
    mask_inv = cv2.bitwise_not(mask)

    # Segment cloak area and replace with background
    cloak_area = cv2.bitwise_and(bg, bg, mask=mask)
    non_cloak_area = cv2.bitwise_and(frame, frame, mask=mask_inv)
    final_output = cv2.addWeighted(cloak_area, 1, non_cloak_area, 1, 0)

    # --- DISPLAY ---
    cv2.imshow("🪄 Invisibility Cloak", final_output)
    cv2.imshow("🎭 Mask (Debug)", mask)

    # Exit on ESC key
    key = cv2.waitKey(1) & 0xFF
    if key == 27:   # ESC
        break

cap.release()
cv2.destroyAllWindows()
