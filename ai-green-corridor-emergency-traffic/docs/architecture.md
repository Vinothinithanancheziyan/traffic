# Architecture Overview: AI Green Corridor

## 1. Edge Layer (Vision & Telemetry)
The edge layer runs directly on junction cameras or attached Edge AI devices (like Jetson Nano).
- Uses YOLOv8 to detect vehicles.
- Maps detections to specific road lanes.
- Extrapolates congestion and flags if an Emergency Vehicle is present.
- Publishes telemetry as a JSON payload.

## 2. Cloud Layer (Global State & Planning)
The cloud layer aggregates data from all junctions.
- Subscribes to telemetry from Edge nodes.
- Models the city as a dynamic graph.
- Uses D* Lite for rapid recalculation of emergency paths.
- Uses a Reinforcement Learning agent to output an optimal sequence of signal states (Green Corridor).

## 3. Implementation specifics
- In our minimal weekend-build, the edge layer outputs directly to a local JSON file read by the dashboard.
- The cloud planning engine is stubbed with a static path for demonstration, but is architected to scale horizontally via MQTT.
