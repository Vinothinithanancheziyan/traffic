import cv2  # type: ignore


class VideoCaptureWrapper:
    """
    A simple wrapper wrapper to read frames from a webcam or video file.
    """

    def __init__(self, source):
        # Determine if source is an integer (webcam index) or a string (file path)
        try:
            self.source = int(source)
        except ValueError:
            self.source = source

        self.cap = cv2.VideoCapture(self.source)

        if not self.cap.isOpened():
            raise ValueError(f"Unable to open video source: {self.source}")

    def get_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return False, None
        return True, frame

    def release(self):
        self.cap.release()


if __name__ == "__main__":
    # Test capture
    cap = VideoCaptureWrapper(0)
    print("Testing capture from source 0... Press 'q' to quit.")
    while True:
        ret, frame = cap.get_frame()
        if not ret:
            break

        cv2.imshow("Capture Test", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
