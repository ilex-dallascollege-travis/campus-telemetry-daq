# Campus Telemetry DAQ - Officer Runbook

Quick-reference SOP for the Dallas College AI Club telemetry stack (campus-telemetry-daq, tvc-gimbal-testbed, and flatsat-rf-link).

## 1. Branch & PR Workflow
1. Branch off main (feat/<scope>, fix/<scope>, or docs/<scope>).
2. Run local contract checks before pushing: python -m pytest -v
3. Open a Pull Request against main and wait for Campus DAQ CI / verify to pass.
4. Merge once reviewed; if an admin bypass is required on an urgent solo fix, note the reason in the PR comment and delete the merged branch.
5. Sync locally with git checkout main and git pull.

## 2. Telemetry & ICD v1.0 Verification
- Stream mock NDJSON frames: python sim/mock_stream.py
- Confirm ts_ms is monotonically non-decreasing, node_id is non-empty, and ax_g/ay_g/az_g, temp_c, bus_v, and rpm stay within ICD v1.0 bounds.
- Hardware nodes using tvc-gimbal-testbed/firmware/tvc_icd_bridge.h must emit matching NDJSON lines so ingestion and pytest contract tests stay aligned.

## 3. Bench-to-Sim Handoff
1. Export hardware test logs (CSV/NDJSON with timestamp and pitch/attitude columns) into tvc-gimbal-testbed/sim/.
2. Run python sim/compare_sim_real.py to generate the updated RMSE, max overshoot, settling time, and overlay plot (sim/tvc_sim_vs_real.png).
3. Commit plot/metric updates on a PR only after verifying no stale or corrupted serial frames were included.
