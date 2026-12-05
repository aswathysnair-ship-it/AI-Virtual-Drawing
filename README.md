# AI Virtual Drawing Using Hand Gestures

An interactive virtual drawing application built using Python, OpenCV, and MediaPipe. The application allows users to draw on a screen using hand gestures captured through a webcam, without using a mouse or touchscreen.

## Project Overview

This project uses real-time hand tracking and gesture recognition to control drawing actions. The index finger acts as a virtual pen, allowing users to draw directly on the webcam feed.

Users can also change drawing colors and save their drawings as PNG images using specific hand gestures.

## Features

- Real-time hand tracking using MediaPipe.
- Hand landmark detection and finger gesture recognition.
- Virtual drawing using the index finger.
- Multiple drawing colors.
- Persistent drawing lines that remain visible while changing gestures.
- Gesture-based color changing and image saving.
- Save drawings as PNG images.

## Hand Gestures and Their Functions

The application recognizes the following hand gestures:

| Hand Gesture | Finger Position | Function |
|---|---|---|
| ☝️ Draw | Index finger only | Draw using the index fingertip |
| ✌️ Change Color | Index and middle fingers | Switch to the next drawing color |
| 🖐️ Stop Drawing | All five fingers | Stop drawing while keeping existing lines |
| 👍 Save | Thumb only | Save the current drawing as a PNG image |

### Gesture Recognition

The application uses MediaPipe Hands to detect 21 hand landmarks.

The positions of the fingertips are compared with other hand landmarks to determine which fingers are extended. Based on the detected finger pattern, the application identifies the corresponding gesture and performs the required action.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy


## How to Use

1. Run the Python application.
2. Show your hand in front of the webcam.
3. Use the index finger to draw on the screen.
4. Show the index and middle fingers to change the drawing color.
5. Show all five fingers to stop drawing.
6. Show only the thumb to save your drawing.
7. Press `q` on the keyboard to close the application.

## Output

The drawing is saved as:

my_drawing.png

The saved image contains the drawing on a white background without the webcam feed.

The image is saved in the current working directory. Saving again will overwrite the previous image.

## Future Improvements

- Add a dedicated white drawing canvas.
- Implement an eraser gesture.
- Add a graphical color selection menu.
- Allow users to save multiple drawings.
- Improve gesture recognition for different hand orientations.

## Author

Aswathy S Nair

AI/ML and Computer Vision Project
