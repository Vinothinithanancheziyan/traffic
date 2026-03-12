import cv2
import numpy as np

print("Generating dummy video...")
out = cv2.VideoWriter('dummy_traffic.avi', cv2.VideoWriter_fourcc(*'XVID'), 10, (640, 480))
for i in range(50):
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    cv2.putText(frame, f"Mock Frame {i}", (100, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    # Draw a mock vehicle (a white box)
    x = 100 + i * 5
    cv2.rectangle(frame, (x, 300), (x + 50, 350), (255, 255, 255), -1)
    out.write(frame)
out.release()
print("Created dummy_traffic.avi")
