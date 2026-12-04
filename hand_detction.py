
import cv2
import mediapipe as mp

model_path = "hand_landmarker.task"

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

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

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        timestamp += 33

        results = landmarker.detect_for_video(mp_image, timestamp)

        if results.hand_landmarks:

            for hand in results.hand_landmarks:

                for point in hand:
                    x = int(point.x * frame.shape[1])
                    y = int(point.y * frame.shape[0])
                    cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

                tips = [8, 12, 16, 20]
                joints = [6, 10, 14, 18]

                open_fingers = 0

                for tip, joint in zip(tips, joints):
                    if hand[tip].y < hand[joint].y:
                        open_fingers += 1
                if hand[4].x<hand[3].x:
                    open_fingers += 1
                cv2.putText(
                    frame,
                    f"Open Fingers: {open_fingers}/4",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

        cv2.imshow("Finger Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    camera.release()
    cv2.destroyAllWindows()
