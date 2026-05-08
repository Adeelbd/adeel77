import cv2

def live_stream_camera(width=1920, height=1080):
    # Initialize the camera (0 is the default camera, change if you use an external one)
    cap = cv2.VideoCapture(0, cv2.CAP_V4L2)  # Use V4L2 backend instead of GStreamer

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    # Set the camera resolution (optional)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    
    # Get the current resolution (for confirmation)
    current_width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    current_height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    print(f"Camera resolution set to: {int(current_width)}x{int(current_height)}")

    while True:
        # Capture frame-by-frame
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Failed to capture image.")
            break

        # Display the resulting frame
        cv2.imshow('Live Camera Stream', frame)

        # Wait for the 'q' key to be pressed to exit the loop and close the window
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the camera and close the window
    cap.release()
    cv2.destroyAllWindows()

# Set desired resolution (e.g., 1920x1080 for Full HD)
width = 1920
height = 1080

# Run the live stream function
live_stream_camera(width, height)
