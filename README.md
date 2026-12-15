# Fire and Smoke Detection System

A computer vision prototype that looks for fire and smoke in a video using colour and motion. Each frame is converted to HSV, and pixels that look like fire (bright orange/yellow) or smoke (grey/white and moving) are picked out using colour ranges. If enough of the frame matches, a warning is shown on the video.

## Files
- `fire_smoke_detection.py` - the detection code
- `video.mp4` - sample video used for testing (warehouse fire footage)
- `requirements.txt` - libraries needed

## How to run
```
pip install -r requirements.txt
python fire_smoke_detection.py
```

Press `q` to close the video window. To use a webcam instead, change `"video.mp4"` to `0` in the code.

## How it works
1. Read the video frame by frame and resize it
2. Blur the frame and convert it to HSV
3. Fire: pick bright orange/yellow pixels using a colour range
4. Smoke: pick grey/white pixels, then keep only the ones that changed compared to a frame 10 frames earlier (smoke moves slowly, and this ignores the grey floor and walls)
5. Remove small noise from the masks
6. If the masked area is above a limit, show "FIRE DETECTED" or "SMOKE DETECTED"

## Limitations
- It only uses colour and motion, so orange objects, bright lights or moving grey things can give false detections.
- Very bright flames look almost white, so they can be missed.
- Smoke detection is less reliable than fire detection.
- The colour ranges and limits were adjusted for the sample video and may need changing for other videos.

## Built with
Python, OpenCV, NumPy
