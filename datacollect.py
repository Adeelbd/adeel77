import cv2
import time
import os

def capture_images_from_camera(interval_ms, output_folder, num_images, image_prefix="image"):
    # Create the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Initialize the camera
    cap = cv2.VideoCapture(0)  # 0 is the default camera, change if you use an external one

    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print(f"Capturing {num_images} images...")

    image_counter = 0
    while image_counter < num_images:
        # Capture a frame
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture image.")
            break

        # Create image filename
        image_filename = os.path.join(output_folder, f"{image_prefix}_{image_counter}.jpg")

        # Save the image
        cv2.imwrite(image_filename, frame)
        print(f"Image {image_filename} saved.")
        
        # Increment image counter
        image_counter += 1
        
        # Wait for the specified interval (in milliseconds)
        time.sleep(interval_ms / 1000.0)

    # Release the camera
    cap.release()
    print("Capture complete.")

# Set the interval in milliseconds, folder name, and number of images to capture
interval_ms = 400  # 200 ms interval
output_folder = "captured_images"
image_prefix = "capture"
num_images = int(input("How many images would you like to capture? "))

# Run the capture function
capture_images_from_camera(interval_ms, output_folder, num_images, image_prefix)
