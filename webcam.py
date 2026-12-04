import cv2

# Access laptop webcam
camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        print("Camera not detected")
        break

    # Display live video
    cv2.imshow("Hand Gesture Project", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()