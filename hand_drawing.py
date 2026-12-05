
import cv2
import mediapipe as mp
import numpy as np

mphands = mp.solutions.hands
mp_drawings = mp.solutions.drawing_utils

hand = mphands.Hands()

video = cv2.VideoCapture(0)

tipids = [4, 8, 12, 16, 20]

prev_point = None
drawing_points = []

# NEW: Available drawing colors
colors = [
    (0, 0, 255),       # Red
    (0, 255, 0),       # Green
    (255, 0, 0),       # Blue
    (0, 255, 255),     # Yellow
    (255, 0, 255),     # Magenta
    (255, 255, 255)    # White
]

color_index = 0
draw_color = colors[color_index]

# NEW: Prevent repeated color changes and saves
prev_gesture = None

while True:
    suc, img = video.read()

    if not suc:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    img1 = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hand.process(img1)

    gesture = "NO HAND"

    if result.multi_hand_landmarks:

        for handlms in result.multi_hand_landmarks:

            lmlist = []

            # Get landmark coordinates
            for id, lm in enumerate(handlms.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmlist.append([id, cx, cy])

            finger_list = []

            if len(lmlist) == 21:

                # Thumb detection
                if lmlist[20][1] < lmlist[8][1]:
                    if lmlist[4][1] < lmlist[3][1]:
                        finger_list.append(0)
                    else:
                        finger_list.append(1)
                else:
                    if lmlist[4][1] > lmlist[3][1]:
                        finger_list.append(0)
                    else:
                        finger_list.append(1)

                # Other four fingers
                for i in range(1, 5):
                    if lmlist[tipids[i]][2] > lmlist[tipids[i] - 2][2]:
                        finger_list.append(0)
                    else:
                        finger_list.append(1)

                # Gesture detection
                if finger_list == [0, 1, 0, 0, 0]:
                    gesture = "DRAW"

                elif finger_list == [0, 1, 1, 0, 0]:
                    gesture = "CHANGE COLOR"

                elif finger_list == [1, 1, 1, 1, 1]:
                    gesture = "STOP DRAWING"

                elif finger_list == [1, 0, 0, 0, 0]:
                    gesture = "SAVE"

                else:
                    gesture = "UNKNOWN GESTURE"

                # Index fingertip coordinates
                cx, cy = lmlist[8][1], lmlist[8][2]

                # NEW: Change color only once per gesture
                if gesture == "CHANGE COLOR":

                    if prev_gesture != "CHANGE COLOR":
                        color_index = (
                            color_index + 1
                        ) % len(colors)

                        draw_color = colors[color_index]

                    prev_point = None

                # NEW: Save drawing only once per gesture
                elif gesture == "SAVE":

                    if prev_gesture != "SAVE":

                        # Create a white canvas
                        canvas = np.ones(
                            (h, w, 3), dtype=np.uint8
                        ) * 255

                        # Draw all saved lines on the canvas
                        for start, end, color in drawing_points:
                            cv2.line(
                                canvas,
                                start,
                                end,
                                color,
                                5
                            )

                        # Save the drawing
                        cv2.imwrite(
                            "my_drawing.png",
                            canvas
                        )

                        print("Drawing saved as my_drawing.png")

                    prev_point = None

                # Original drawing logic
                elif gesture == "DRAW":

                    if prev_point is not None:
                        drawing_points.append(
                            (prev_point, (cx, cy), draw_color)
                        )

                    prev_point = (cx, cy)

                else:
                    prev_point = None

                prev_gesture = gesture

            mp_drawings.draw_landmarks(
                img, handlms, mphands.HAND_CONNECTIONS
            )

    else:
        prev_point = None
        prev_gesture = None

    # Display previous drawing lines
    for start, end, color in drawing_points:
        cv2.line(img, start, end, color, 5)

    # Display gesture name
    cv2.putText(
        img, gesture, (30, 60),
        cv2.FONT_HERSHEY_SIMPLEX, 1.2,
        (0, 255, 0), 3
    )

    # NEW: Display current color
    cv2.putText(
        img, "COLOR", (30, 110),
        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
        draw_color, 2
    )

    cv2.imshow("AI VIRTUAL DRAWING", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
hand.close()
cv2.destroyAllWindows()
