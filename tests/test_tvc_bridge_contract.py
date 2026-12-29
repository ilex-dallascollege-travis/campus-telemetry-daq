import importlib.util
import json
from pathlib import Path


def _load_required_keys():
    contract_path = Path(__file__).resolve().parent / "test_icd_contract.py"
    spec = importlib.util.spec_from_file_location("test_icd_contract", contract_path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod.REQUIRED_KEYS


REQUIRED_KEYS = _load_required_keys()


def test_tvc_icd_bridge_sample_frame():
    # Mirrors emit_icd_v1_packet("tvc-gimbal-01", ...) in tvc-gimbal-testbed/firmware/tvc_icd_bridge.h
    sample_line = '{"ts_ms":12450,"node_id":"tvc-gimbal-01","ax_g":0.120,"ay_g":-0.045,"az_g":1.002,"temp_c":34.50,"bus_v":12.420,"rpm":0}'
    pkt = json.loads(sample_line)

    assert set(pkt.keys()) == REQUIRED_KEYS
    assert pkt["node_id"] == "tvc-gimbal-01"
    assert isinstance(pkt["ts_ms"], int) and pkt["ts_ms"] >= 0
    assert -16.0 <= pkt["ax_g"] <= 16.0
    assert -16.0 <= pkt["ay_g"] <= 16.0
    assert -16.0 <= pkt["az_g"] <= 16.0
    assert -40.0 <= pkt["temp_c"] <= 150.0
    assert 0.0 <= pkt["bus_v"] <= 24.0
    assert isinstance(pkt["rpm"], int) and pkt["rpm"] >= 0
