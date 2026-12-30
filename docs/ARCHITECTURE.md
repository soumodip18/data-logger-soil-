# System Architecture

1. **Edge Layer (`firmware/`)**: C++/MicroPython soil nodes buffer readings locally and transmit JSON payloads over Wi-Fi/LoRa/MQTT.
2. **Ingestion Layer (`ingestion/`)**: FastAPI validates payloads against `schemas/telemetry.schema.json` and writes append-only records.
3. **Storage Layer (`database/`)**: PostgreSQL + PostGIS (EPSG:4326 polygons) + TimescaleDB (10-year time-series hypertable) + `audit_log`.
4. **Analytics & ML (`analytics/`, `ml/`)**: Computes SOC stock, CO2e, Day 0 deltas, OLS annualized trends, NPK balances, anomaly flags, and forecasts.
5. **Presentation (`dashboard/`)**: Dedicated dashboard per approved project showing Day 0 vs. Current vs. Year-over-Year tallies.
