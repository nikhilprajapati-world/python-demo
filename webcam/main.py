import cv2

# Open the default webcam
camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        print("Could not access webcam")
        break

    # Display the webcam feed
    cv2.imshow("Webcam", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Release the webcam and close the window
camera.release()
cv2.destroyAllWindows()
