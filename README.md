# Campus Telemetry & Anomaly-Detection DAQ

Collaborative student engineering telemetry platform built by the Dallas College AI Club. Streams 10 Hz sensor telemetry (IMU, thermal, bus voltage, RPM) using a locked JSON Interface Control Document (`ICD.md`), logs data for real-time anomaly detection, and displays live metrics on a local pit dashboard.

## Architecture & Team Ownership
- **Systems Lead:** ICD v1.0 governance, repo/PR reviews, hardware integration, field deployment.
- **Edge Node (`edge/`):** ESP32/RPi sensor acquisition emitting ICD v1.0 NDJSON packets.
- **Ingestion & ML (`ingestion/`):** SQLite/CSV logger + rolling Z-score anomaly detector.
- **Pit Dashboard (`dashboard/`):** Local web UI for real-time telemetry and anomaly alerts.
- **QA & Simulation (`sim/`):** Synthetic stream generator (`sim/mock_stream.py`) with injected thermal/vibration spikes for hardware-free testing.

## Quick Start (Hardware-Free Simulation)

    python sim/mock_stream.py
