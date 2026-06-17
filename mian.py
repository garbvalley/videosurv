import os
import cv2
import time
import datetime
from pathlib import Path

# 1. Initialize the camera
cap = cv2.VideoCapture(0)  # Use 0 for the default webcam

# 2. Settings
min_contour_area = 500  # Minimum size of object to detect motion (adjust as needed)
recording_duration = 10  # Duration to record in seconds after motion is detected
fps = 20.0  # Frame rate for recording

# Video writer variables
is_recording = False
recording_end_time = 0
out = None

# We use background subtraction to detect motion
fgbg = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=25, detectShadows=True)

print("Press 'q' in the video window to exit.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Get current timestamp for the overlay
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 3. Motion Detection
    fgmask = fgbg.apply(frame)
    # Remove noise
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    fgmask = cv2.morphologyEx(fgmask, cv2.MORPH_OPEN, kernel)
    
    # Find contours (moving objects)
    contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    motion_detected = False
    for contour in contours:
        if cv2.contourArea(contour) > min_contour_area:
            motion_detected = True
            break  # Motion confirmed

    # 4. Trigger Recording logic
    if motion_detected:
        if not is_recording:
            is_recording = True
            filename = f"motion_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            # 1. Define your directory path and file name
            output_dir = "./recording/"  # Use raw string 'r' for Windows paths
            
            full_path = os.path.join(output_dir, filename)

            # Ensure the destination folder exists before writing
            os.makedirs(output_dir, exist_ok=True)

            # Setup the video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            frame_width = int(cap.get(3))
            frame_height = int(cap.get(4))
            out = cv2.VideoWriter(full_path, fourcc, fps, (frame_width, frame_height))
            print(f"Motion detected! Started recording: {filename}")
            
        # Reset the timer every time new motion is detected
        recording_end_time = time.time() + recording_duration

    # 5. Handle recording persistence
    if is_recording:
        if time.time() < recording_end_time:
            out.write(frame)
        else:
            is_recording = False
            out.release()
            print("Recording stopped.")

    # 6. Add timestamp overlay to the live view
    cv2.putText(frame, current_time, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # Show the video feed
    cv2.imshow('Motion Detection Camera', frame)

    # Break the loop when 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up
cap.release()
if is_recording and out is not None:
    out.release()
cv2.destroyAllWindows()
