# AI Green Corridor Emergency Traffic

## Problem Statement
Urban traffic congestion significantly delays emergency response vehicles, often leading to critical mission failures and loss of life. Traditional traffic signal systems are rigid and cannot dynamically adapt to the real-time presence of ambulances, fire trucks, or police vehicles navigating through busy junctions.

## Solution Summary
This project provides a minimal prototype for an "AI Green Corridor" system. Using edge devices (cameras) running YOLOv8 object detection, the system identifies emergency vehicles and maps lane densities. This telemetry data is streamed to a cloud planner that proactively schedules "green corridors"—dynamically clearing paths for emergency vehicles using reinforcement learning and path planning algorithms.

## Tech Stack
- **Edge AI:** YOLOv8 (via `ultralytics`), OpenCV
- **Backend / Cloud:** Python, Paho-MQTT
- **Path Planning:** D* Lite / Reinforcement Learning (Stubs included)
- **Dashboard:** Streamlit
- **Simulation:** SUMO (optional integration stub)

## How to Run Prototype (Weekend-Build Mode)
This minimal prototype runs the edge processing and dashboard on a single machine, simulating the end-to-end flow.

> [!IMPORTANT]
> All commands should be run from the project root directory (`ai-green-corridor-emergency-traffic`).

1. **Setup Environment**:
   ```powershell
   # Create a virtual environment (if not already done)
   python -m venv venv

   # Activate on Windows (PowerShell)
   .\venv\Scripts\Activate.ps1

   # Activate on Windows (Command Prompt)
   .\venv\Scripts\activate.bat

   # Activate on Mac/Linux
   source venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt
   ```

   > [!TIP]
   > If PowerShell blocks the activation script, run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` in your terminal session.

2. **Run Edge Detection**:
   In your terminal, run the YOLO detection simulator:
   ```bash
   # Use --source 0 for webcam or --source <video_file> for a local file
   # Add --mock to force simulated detections (perfect for video demos)
   python src/edge/detect_yolo.py --source 0 --mock
   ```

3. **Run Dashboard**:
   In another terminal (with venv activated), run the Streamlit app:
   ```bash
   streamlit run src/dashboard/app_streamlit.py
   ```

## References
This architecture and approach take inspiration from the following key papers:
1. Dynamic Route Planning for Emergency Vehicles based on D* Lite [Link]
2. Reinforcement Learning for Adaptive Traffic Signal Control [Link]
3. Edge-Cloud collaborative computing for intelligent traffic management [Link]
