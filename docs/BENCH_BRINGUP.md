# Hardware Bench Bring-Up Sheet (ICD v1.0)

Use this checklist before and after Dallas College AI Club hardware/RF lab sessions.

## Pre-Power Checks
- Verify common ground across MCU, IMU, RF radio, and bench supply.
- Confirm `bus_v` is within expected rail limits before enabling gimbal/servo power.
- Confirm static IMU reads near gravity (`az_g` ~ `1.0`) and `rpm` is `0` at rest.

## Capture Rules
- Log raw NDJSON only to `logs/bench_YYYY-MM-DD.ndjson`.
- Do not mix human debug text on the same serial/NDJSON stream.
- Keep RF link metadata (`rssi_dbm`, `snr_db`) in a sidecar file so strict `REQUIRED_KEYS` validation stays green.

## End-of-Session Handoff
- Validate captured lines against ICD v1.0 keys: `ts_ms`, `node_id`, `ax_g`, `ay_g`, `az_g`, `temp_c`, `bus_v`, `rpm`.
- Copy the session log into `tvc-gimbal-testbed/sim/` and run `compare_sim_real.py`.
- Commit or archive the dated log with the testbed/node ID in the filename.
