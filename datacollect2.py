import cv2
import time
import os

def capture_images_from_camera_live_stream(interval_ms, output_folder, num_images, width=1920, height=1080, image_prefix="capture"):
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

    # Create the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    image_counter = 0
    start_time = time.time()

    while image_counter < num_images:
        # Capture frame-by-frame
        ret, frame = cap.read()

        if not ret:
            print("Error: Failed to capture image.")
            break

        # Display the live stream window
        cv2.imshow('Live Camera Stream', frame)

        # Capture image at specified intervals
        if time.time() - start_time >= interval_ms / 1000.0:
            # Save the image
            image_filename = os.path.join(output_folder, f"{image_prefix}_{image_counter}.jpg")
            cv2.imwrite(image_filename, frame)
            print(f"Image {image_filename} saved.")
            image_counter += 1
            start_time = time.time()  # Reset the timer

        # Wait for the 'q' key to be pressed to exit the loop and close the window
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Release the camera and close the window
    cap.release()
    cv2.destroyAllWindows()
    print("Capture complete.")

# Set desired resolution and other parameters
width = 1920  # Full HD resolution
height = 1080
interval_ms = 200  # 200 ms interval for image capture
output_folder = "super-2019"
image_prefix = "image"
num_images = int(input("How many images would you like to capture? "))

# Run the capture function
capture_images_from_camera_live_stream(interval_ms, output_folder, num_images, width, height, image_prefix)
