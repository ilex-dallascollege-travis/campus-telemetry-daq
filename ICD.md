# Interface Control Document (ICD v1.0) — Campus Telemetry DAQ

## 1. Transport & Rate
- **Protocol:** Line-delimited JSON (NDJSON) over USB Serial (`115200` baud) or local UDP (`127.0.0.1:5005`)
- **Sample Rate:** `10 Hz` (`100 ms` interval)

## 2. Packet Schema

    {
      "ts_ms": 1704067200100,
      "node_id": "daq-01",
      "ax_g": 0.04,
      "ay_g": -0.02,
      "az_g": 0.99,
      "temp_c": 34.6,
      "bus_v": 12.18,
      "rpm": 3240
    }

## 3. Officer Ownership
- **Systems Lead (Ilex Travis):** ICD governance, PR reviews, integration, field deployment.
- **Edge Node (`edge/`):** ESP32/RPi sensor acquisition emitting ICD v1.0 packets.
- **Ingestion & ML (`ingestion/`):** SQLite/CSV logger + real-time rolling Z-score anomaly detector.
- **Pit Dashboard (`dashboard/`):** Live local web dashboard plotting telemetry & anomaly flags.
- **QA & Simulation (`sim/`):** Synthetic stream generator (`mock_stream.py`) & test-day checklist.
