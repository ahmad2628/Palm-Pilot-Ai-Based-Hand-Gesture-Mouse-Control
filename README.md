# Hand Gesture Mouse Control

Control your computer's mouse with hand gestures using your webcam. The project uses **OpenCV** for the camera, **MediaPipe Hands** for hand tracking and **PyAutoGUI** to move the cursor, click, scroll and take screenshots.

## Gestures

| Gesture | Action |
| --- | --- |
| Index finger up (other fingers down) | Move the cursor |
| Touch thumb and index finger (pinch) | Left click |
| Pinch twice within 0.4 seconds | Double click |
| All four fingers open, hand in the upper part of the frame | Scroll up |
| All four fingers open, hand in the lower part of the frame | Scroll down |
| Closed fist | Take a screenshot (saved as `screenshot_<time>.png`) |
| Press `q` in the camera window | Quit |

The cursor is frozen while you pinch, so clicks land where you intended. A short on-screen message confirms each action.

## Requirements

- Python **3.10** (MediaPipe versions with the `mp.solutions` API do not support the newest Python releases)
- A webcam

Libraries (see `requirements.txt`):

- opencv-python
- mediapipe==0.10.21
- pyautogui
- numpy

## Installation

```bash
git clone <your-repository-url>
cd <repository-folder>

# Windows
py -3.10 -m venv gesture_env
gesture_env\Scripts\activate


pip install -r requirements.txt
```

On Windows PowerShell, if activation is blocked, run this once:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Usage

```bash
python main.py
```

Show your hand to the camera and use the gestures above. Press `q` in the camera window to stop.

## Tips

- Use good, even lighting and keep your hand fully inside the camera frame.
- Keep your palm facing the camera with your fingers pointing up. Finger detection assumes an upright hand.
- If the cursor feels too slow or too jumpy, change `smooth` (higher is smoother but slower) and `margin` (the camera border that is ignored) at the top of `main.py`.
- If the wrong camera opens, change `cv2.VideoCapture(0)` to `1`.

## How it works

1. OpenCV reads a frame from the webcam and flips it like a mirror.
2. MediaPipe finds 21 landmarks on the hand.
3. A finger counts as open when its tip is above its middle joint.
4. The distance between the thumb tip and index tip decides a pinch (click).
5. PyAutoGUI performs the mouse and screenshot actions.

## Project structure

```
main.py            # the application
requirements.txt   # Python dependencies
.gitignore         # keeps the virtual environment and screenshots out of Git
README.md          # this file
```

## Notes

- Moving the real mouse can interfere with other work. Quit with `q` before using the computer normally.
- The cursor is kept a few pixels away from the screen corners so PyAutoGUI's corner fail-safe does not stop the program.
