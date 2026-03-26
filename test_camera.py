import cv2

def test_cameras():
    # Try indices 0, 1, and 2
    for index in range(3):
        print(f"Checking camera index {index}...")
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            print(f"[SUCCESS] Camera index {index} is available.")
            ret, frame = cap.read()
            if ret:
                # Add text to the frame to identify the index
                cv2.putText(frame, f"Testing Index: {index}", (50, 50), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.imshow(f"Camera Index {index}", frame)
                print(f"Showing feed for index {index}. Press any key to try next.")
                cv2.waitKey(0)
                cv2.destroyWindow(f"Camera Index {index}")
            cap.release()
        else:
            print(f"[FAILED] Camera index {index} is not available.")

if __name__ == "__main__":
    print("Starting camera test. Press any key to cycle through available cameras.")
    test_cameras()
    print("Test complete.")