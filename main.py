
import cv2
import mediapipe as mp

# Model file
model_path = "hand_landmarker.task"

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Model configuration
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2
)

with HandLandmarker.create_from_options(options) as landmarker:

    camera = cv2.VideoCapture(0)
    timestamp = 0

    while camera.isOpened():

        success, frame = camera.read()

        if not success:
            break

        # Mirror camera view
        frame = cv2.flip(frame, 1)

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        timestamp += 33

        results = landmarker.detect_for_video(
            mp_image, timestamp
        )

        # Display title
        cv2.putText(
            frame,
            "HAND GESTURE RECOGNITION",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        if results.hand_landmarks:

            for i, hand in enumerate(results.hand_landmarks):

                # Draw hand landmarks
                for point in hand:

                    x = int(point.x * frame.shape[1])
                    y = int(point.y * frame.shape[0])

                    cv2.circle(
                        frame,
                        (x, y),
                        5,
                        (0, 255, 0),
                        -1
                    )

                # Finger tips and joints
                tips = [8, 12, 16, 20]
                joints = [6, 10, 14, 18]

                open_fingers = 0

                # Count four fingers
                for tip, joint in zip(tips, joints):

                    if hand[tip].y < hand[joint].y:
                        open_fingers += 1

                # Detect thumb using handedness
                hand_label = results.handedness[i][0].category_name

                if hand_label == "Right":
                    if hand[4].x < hand[3].x:
                        open_fingers += 1

                else:
                    if hand[4].x > hand[3].x:
                        open_fingers += 1

                # Display information
                wrist_x = int(hand[0].x * frame.shape[1])
                wrist_y = int(hand[0].y * frame.shape[0])

                cv2.putText(
                    frame,
                    f"{hand_label} Hand: {open_fingers}/5",
                    (max(10, wrist_x - 50), max(60, wrist_y - 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

        else:
            cv2.putText(
                frame,
                "No Hand Detected",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        cv2.imshow("Hand Gesture Recognition", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()
