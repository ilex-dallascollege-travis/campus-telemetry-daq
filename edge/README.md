# Edge Sensor Node (`edge/`)
**Owner:** Officer 1  
**Target Hardware:** ESP32 DevKit V1 + MPU-6050 (I2C: SDA=21, SCL=22)  

## Definition of Done
- Stream valid `ICD.md` v1.0 NDJSON packets at 10 Hz (`115200` baud USB Serial or Wi-Fi UDP).
- Zero JSON parse errors over a continuous 60-second bench run.
