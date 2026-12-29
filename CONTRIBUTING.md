# Contributing to Campus Telemetry DAQ

## Branching & Pull Request Workflow
1. Never push directly to `main`.
2. Create a feature branch for your assigned module:
   - Edge Node: `feat/edge-esp32`
   - Ingestion & ML: `feat/ingest-ml`
   - Pit Dashboard: `feat/pit-dashboard`
   - QA & Simulation: `feat/qa-udp`
3. Verify your code against `ICD.md` v1.0 and run `python sim/mock_stream.py` before opening a PR.
4. Open a Pull Request targeting `main` and request review from the Systems Lead.
5. **48-Hour Rule:** If you are blocked for more than 48 hours, message the officer chat for a 15-minute pair-debug session.
