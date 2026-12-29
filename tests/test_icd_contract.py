import json
import subprocess
import sys

REQUIRED_KEYS = {"ts_ms", "node_id", "ax_g", "ay_g", "az_g", "temp_c", "bus_v", "rpm"}


def collect_mock_packets():
    proc = subprocess.run(
        [sys.executable, "sim/mock_stream.py"],
        capture_output=True,
        text=True,
        check=True,
        timeout=20,
    )
    packets = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if line.startswith("{") and line.endswith("}"):
            packets.append(json.loads(line))
    return packets


def test_icd_v1_schema_and_types():
    packets = collect_mock_packets()
    assert len(packets) == 50, f"Expected 50 packets, got {len(packets)}"

    prev_ts = 0
    for idx, pkt in enumerate(packets):
        assert set(pkt.keys()) == REQUIRED_KEYS, f"Packet {idx} key mismatch: {pkt.keys()}"
        assert isinstance(pkt["ts_ms"], int) and pkt["ts_ms"] >= prev_ts
        prev_ts = pkt["ts_ms"]

        assert isinstance(pkt["node_id"], str) and len(pkt["node_id"]) > 0
        for fkey in ("ax_g", "ay_g", "az_g", "temp_c", "bus_v"):
            assert isinstance(pkt[fkey], (int, float)), f"{fkey} must be numeric"
        assert isinstance(pkt["rpm"], int) and pkt["rpm"] >= 0

        # Physical sanity bounds
        assert -16.0 <= pkt["ax_g"] <= 16.0
        assert -40.0 <= pkt["temp_c"] <= 150.0
        assert 0.0 <= pkt["bus_v"] <= 24.0


def test_anomaly_fixture_present():
    packets = collect_mock_packets()
    anomalies = [p for p in packets if abs(p["ax_g"]) > 1.0 and p["temp_c"] > 50.0]
    assert len(anomalies) >= 5, "Mock stream must inject >=5 vibration+thermal anomaly frames"
