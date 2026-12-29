# Campus Telemetry & Anomaly-Detection DAQ

![Campus DAQ CI](https://github.com/ilex-dallascollege-travis/campus-telemetry-daq/actions/workflows/ci.yml/badge.svg)

Modular, real-time Data Acquisition (DAQ) and anomaly-detection platform engineered by the **Dallas College AI Club**. Streams 10 Hz sensor telemetry (3-axis IMU, thermal, bus voltage, RPM) over a locked JSON Interface Control Document (`ICD.md`), logs mission data for live 3-sigma anomaly detection, and displays real-time health metrics on a local pit dashboard.

## System Architecture

    [Physical Rig] --(I2C/ADC)--> [edge/ ESP32 Node]
                                         |
                          10 Hz NDJSON (Serial / UDP)
                                         v
                              [ingestion/ Python + ML]
                               |-- SQLite / CSV Mission Log
                               |-- Rolling Z-Score Anomaly Engine
                                         |
                                         v
                              [dashboard/ Live Pit UI]

## Subsystem Ownership & Sprint Status

| Subsystem | Directory | Owner | Status |
| :--- | :--- | :--- | :--- |
| **Systems & ICD Governance** | `ICD.md` | Systems Lead (Ilex Travis) | Locked (v1.0) |
| **QA & Mock Telemetry** | `sim/` | Officer 4 | Active (`mock_stream.py`) |
| **Edge Sensor Node** | `edge/` | Officer 1 | Ready for Branch |
| **Ingestion & ML Pipeline** | `ingestion/` | Officer 2 | Ready for Branch |
| **Live Pit Dashboard** | `dashboard/` | Officer 3 | Ready for Branch |

## Quick Start (Hardware-Free Simulation)

    pip install -r requirements.txt
    python sim/mock_stream.py

## Contributing
See `CONTRIBUTING.md` for branch naming, PR templates, and ICD compliance rules.
