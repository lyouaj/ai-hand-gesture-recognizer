import cv2
import mediapipe as mp

# MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Webcam
cap = cv2.VideoCapture(0)


while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Mirror image
    frame = cv2.flip(frame, 1)

    # Convert BGR -> RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hand
    results = hands.process(rgb_frame)

    finger_count = 0
    gesture = ""

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            # Draw landmarks
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            lm = hand_landmarks.landmark

            # -------------------------
            # Finger counting
            # -------------------------

            # Thumb
            if lm[4].x < lm[3].x:
                finger_count += 1

            # Index
            if lm[8].y < lm[6].y:
                finger_count += 1

            # Middle
            if lm[12].y < lm[10].y:
                finger_count += 1

            # Ring
            if lm[16].y < lm[14].y:
                finger_count += 1

            # Pinky
            if lm[20].y < lm[18].y:
                finger_count += 1

            # -------------------------
            # Thumb gesture
            # -------------------------

            # Check if other four fingers are closed
            other_fingers_closed = (
                lm[8].y > lm[6].y and
                lm[12].y > lm[10].y and
                lm[16].y > lm[14].y and
                lm[20].y > lm[18].y
            )

            if other_fingers_closed:

                # Thumb UP
                if lm[4].y < lm[3].y:
                    gesture = "GOOD 👍"

                # Thumb DOWN
                elif lm[4].y > lm[3].y:
                    gesture = "BAD 👎"

    # -------------------------
    # Display finger count
    # -------------------------

    cv2.putText(
        frame,
        f"Fingers: {finger_count}",
        (20, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 255, 0),
        3
    )

    # -------------------------
    # Display gesture
    # -------------------------

    if gesture:

        cv2.putText(
            frame,
            gesture,
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            3
        )

    # Show camera
    cv2.imshow("AI Hand Gesture", frame)

    # Q = quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
hands.close()
cv2.destroyAllWindows()