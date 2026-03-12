import cv2  # type: ignore
import json
import time
import argparse

try:
    from ultralytics import YOLO  # type: ignore

    HAS_YOLO = True
except ImportError:
    HAS_YOLO = False
    print(
        "Warning: ultralytics not installed (e.g., due to low disk space). Running in mock inference mode."
    )

# For the weekend-build prototype, we'll write stats to a local JSON file that the dashboard reads.
STATS_FILE = "traffic_stats.json"


class MockBox:
    def __init__(self, xyxy, cls_id, conf):
        self.xyxy = [xyxy]
        self.cls = [cls_id]
        self.conf = [conf]


class MockResult:
    def __init__(self, boxes):
        self.boxes = boxes


def detect(source=0, force_mock=False, junction_id="J1"):
    if HAS_YOLO and not force_mock:
        print(f"[{junction_id}] Loading YOLOv8 model... (Using basic yolov8n.pt for demo)")
        model_real = YOLO("yolov8n.pt")
        def model(frame, verbose=False):
            return model_real(frame, verbose=verbose)
    else:
        if force_mock:
            print(f"[{junction_id}] Forcing MOCK inference mode for demonstration.")
        # Define a mock model function
        def model(frame, verbose=False):
            # Generate deterministic mock detections for the demo based on the frame dimensions
            # Let's say we detect 1 car in lane 0, 2 cars in lane 1, 0 in lane 2
            boxes = [
                MockBox([50, 200, 150, 300], 2, 0.9),  # Car in lane 0
                MockBox([250, 250, 350, 320], 2, 0.8),  # Car in lane 1
                MockBox([270, 150, 330, 220], 3, 0.7),  # Motorcycle in lane 1
            ]
            return [MockResult(boxes)]

    # Normally we would map classes to specific IDs, like 'ambulance' or 'fire truck'
    # YOLO COCO dataset uses classes like 2: car, 3: motorcycle, 5: bus, 7: truck
    VEHICLE_CLASSES = [2, 3, 5, 7]

    # We will simulate an emergency vehicle by pressing 'e' or just randomly if needed,
    # or by detecting a specific class/color if fine-tuned.
    # For this demo, let's treat any 'truck' (class 7) or 'bus' (class 5) as a potential emergency vehicle
    # just to see the signals flip.

    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        print(f"Error: Could not open source {source}")
        return

    print(
        "Starting inference... Press 'q' to quit, 'e' to toggle mock emergency state manually."
    )

    mock_emergency = False

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame or reached end of video.")
            break

        # Run YOLO inference (or mock wrapper)
        results = model(frame, verbose=False)  # type: ignore
        result = results[0]

        lane_counts = [0, 0, 0]  # Example: 3 lanes
        emergency_detected = mock_emergency

        # Simple heuristic lane mapping based on x-coordinate
        height, width = frame.shape[:2]
        lane_width = width // 3

        # Analyze detections
        for box in result.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Center of bounding box
            cx = (x1 + x2) // 2

            if cls_id in VEHICLE_CLASSES and conf > 0.4:
                # Map to lane
                lane_idx = min(2, cx // lane_width)
                lane_counts[lane_idx] += 1

                # Highlight emergency vehicles (we'll pretend trucks/buses are emergency for demo unless manual)
                color = (0, 255, 0)  # Green for normal car

                if cls_id in [5, 7]:  # Bus/Truck
                    emergency_detected = True
                    color = (0, 0, 255)  # Red for EV
                    cv2.putText(
                        frame,
                        "EMERGENCY VEHICLE",
                        (x1, max(y1 - 10, 0)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        color,
                        2,
                    )

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        # Draw lane dividers
        cv2.line(frame, (lane_width, 0), (lane_width, height), (255, 255, 255), 2)
        cv2.line(
            frame, (lane_width * 2, 0), (lane_width * 2, height), (255, 255, 255), 2
        )

        # Publish JSON locally (shared state for all junctions)
        current_state = {}
        if os.path.exists(STATS_FILE):
            try:
                with open(STATS_FILE, "r") as f:
                    current_state = json.load(f)
            except Exception:
                pass

        current_state[junction_id] = {
            "junction_id": junction_id,
            "timestamp": time.time(),
            "lane_counts": lane_counts,
            "emergency": emergency_detected,
        }

        # Output JSON locally for dashboard to pick up
        with open(STATS_FILE, "w") as f:
            json.dump(current_state, f)

        # Optional: Print for debugging
        print(
            f"[{junction_id}] Lanes: {lane_counts} | Emergency: {emergency_detected}"
        )

        # Display
        cv2.putText(
            frame,
            f"Lanes: {lane_counts}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 0),
            2,
        )
        cv2.putText(
            frame,
            f"Emergency: {emergency_detected}",
            (10, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255) if emergency_detected else (255, 255, 0),
            2,
        )

        # Save frame for Streamlit Dashboard (one per junction)
        frame_filename = f"latest_frame_{junction_id}.jpg"
        temp_filename = f"temp_{frame_filename}"
        cv2.imwrite(temp_filename, frame)
        try:
            os.replace(temp_filename, frame_filename)
        except Exception as e:
            print(f"Error updating frame: {e}")

        cv2.imshow(f"Intersection Camera {junction_id}", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("e"):
            mock_emergency = not mock_emergency
            print(f"Mock Emergency toggled to: {mock_emergency}")

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source", default=0, help="Camera source (0 for webcam, or video filepath)"
    )
    parser.add_argument(
        "--mock", action="store_true", help="Force mock detections for demonstration"
    )
    parser.add_argument(
        "--junction", default="J1", help="Junction ID (e.g. J1, J2, J3)"
    )
    args = parser.parse_args()

    # Try parsing source to int if it's a digit
    try:
        source = int(args.source)
    except ValueError:
        source = args.source

    import os
    detect(source, force_mock=args.mock, junction_id=args.junction)
