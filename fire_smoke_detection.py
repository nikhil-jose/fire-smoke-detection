import cv2
import numpy as np

video = cv2.VideoCapture("video.mp4")   # use 0 for webcam
old_frames = []                          # keeps the last few gray frames

while True:
    ret, frame = video.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 360))
    blur = cv2.GaussianBlur(frame, (5, 5), 0)
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(blur, cv2.COLOR_BGR2GRAY)

    # smoke moves slowly, so compare with a frame from 10 frames ago
    old_frames.append(gray)
    if len(old_frames) < 11:
        continue
    old_gray = old_frames.pop(0)

    diff = cv2.absdiff(gray, old_gray)
    motion_mask = cv2.threshold(diff, 15, 255, cv2.THRESH_BINARY)[1]

    # fire: bright orange/yellow pixels
    fire_low = np.array([0, 100, 200])
    fire_high = np.array([35, 255, 255])
    fire_mask = cv2.inRange(hsv, fire_low, fire_high)

    # smoke: grey/white pixels that are also moving
    # (without the motion check, grey floors and walls get detected too)
    smoke_low = np.array([0, 0, 110])
    smoke_high = np.array([180, 50, 255])
    smoke_mask = cv2.inRange(hsv, smoke_low, smoke_high)
    smoke_mask = cv2.bitwise_and(smoke_mask, motion_mask)

    # clean up small noise
    kernel = np.ones((5, 5), np.uint8)
    fire_mask = cv2.morphologyEx(fire_mask, cv2.MORPH_OPEN, kernel)
    smoke_mask = cv2.morphologyEx(smoke_mask, cv2.MORPH_OPEN, kernel)

    # what percent of the frame is fire/smoke
    total = frame.shape[0] * frame.shape[1]
    fire_percent = np.count_nonzero(fire_mask) / total * 100
    smoke_percent = np.count_nonzero(smoke_mask) / total * 100

    if fire_percent > 0.3:
        cv2.putText(frame, "FIRE DETECTED", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    if smoke_percent > 2:
        cv2.putText(frame, "SMOKE DETECTED", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    cv2.imshow("Fire and Smoke Detection", frame)
    cv2.imshow("Fire mask", fire_mask)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
