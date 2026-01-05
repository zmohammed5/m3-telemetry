# System Logs

This directory contains application logs from the DAQ system.

## Log Files

Logs are automatically created when the system runs:
- `daq_YYYYMMDD_HHMMSS.log` - Main application logs
- Rotated automatically when they reach 10 MB
- Up to 5 backup files kept

## Log Levels

- **DEBUG:** Detailed diagnostic information
- **INFO:** General informational messages
- **WARNING:** Warning messages (non-critical issues)
- **ERROR:** Error messages (failures that don't stop the system)
- **CRITICAL:** Critical errors (system failures)

## Viewing Logs

### Live tail (if running as service)
```bash
sudo journalctl -u daq -f
```

### View specific log file
```bash
tail -f logs/daq_20251214_143022.log
```

### Search logs for errors
```bash
grep ERROR logs/*.log
```

### Filter by time range
```bash
grep "2025-12-14 14:" logs/daq_20251214_143022.log
```

## Common Log Messages

### Normal Operation
```
INFO - Initializing sensors...
INFO - OBD-II: ISO 15765-4 (CAN 11/500)
INFO - Accelerometer connected
INFO - GPS connected to gpsd daemon
INFO - Temperature: 5 sensors
INFO - Starting data collection...
INFO - Session: 300.0s | Samples: 15000 | Rate: 50.0 Hz
```

### Warnings
```
WARNING - GPS fix timeout
WARNING - Temperature warning: brake_fluid
WARNING - High standard deviation - vehicle may have moved during calibration
```

### Errors
```
ERROR - Failed to connect to OBD-II adapter
ERROR - Error reading GPS: timeout
ERROR - Temperature sensors initialization failed
```

## Troubleshooting

If you see repeated errors:
1. Check sensor connections
2. Verify services are running (`gpsd`, `bluetooth`)
3. Run sensor test: `python scripts/test_sensors.py`
4. Check system resources: `htop`

## Log Rotation

Configured in `config/system_config.json`:
```json
"logging": {
  "max_file_size_mb": 10,
  "backup_count": 5
}
```

Old logs are automatically rotated and compressed.
