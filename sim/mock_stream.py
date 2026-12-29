import json
import math
import random
import time

def run_mock_stream(packets=50, rate_hz=10.0):
    random.seed(42)
    print(f"[INFO] Streaming {packets} synthetic ICD v1.0 packets at {rate_hz} Hz...")
    for i in range(packets):
        anomaly = (25 <= i <= 30)  # Inject thermal + vibration spike
        pkt = {
            "ts_ms": int(time.time() * 1000),
            "node_id": "daq-sim-01",
            "ax_g": round(random.gauss(0.0, 0.03) + (1.85 if anomaly else 0.0), 3),
            "ay_g": round(random.gauss(0.0, 0.03), 3),
            "az_g": round(0.98 + random.gauss(0.0, 0.02), 3),
            "temp_c": round(34.5 + 0.05 * i + (18.0 if anomaly else 0.0), 2),
            "bus_v": round(12.2 - 0.002 * i, 3),
            "rpm": int(3200 + 150 * math.sin(i * 0.3)),
        }
        print(json.dumps(pkt))
        time.sleep(1.0 / rate_hz)
    print("[OK] Mock telemetry stream complete.")

if __name__ == "__main__":
    run_mock_stream()
