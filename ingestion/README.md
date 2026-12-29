# Ingestion & Anomaly Detection (`ingestion/`)
**Owner:** Officer 2  

## Definition of Done
- Implement `ingest.py` to read NDJSON from `stdin`, Serial, or UDP and log every packet to SQLite/CSV.
- Flag anomalies when `abs(ax_g) > 1.0` or `temp_c` exceeds a 3-sigma rolling Z-score.
- Verify with: `python sim/mock_stream.py | python ingestion/ingest.py` (must catch spikes at packets 25-30).
