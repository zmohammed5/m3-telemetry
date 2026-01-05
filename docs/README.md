# Documentation

Complete documentation for the BMW M3 Data Acquisition System.

## Documentation Structure

### User Documentation
- **[../README.md](../README.md)** - Main user guide and reference
- **[../QUICKSTART.md](../QUICKSTART.md)** - 30-minute quick start guide
- **[../CONTRIBUTING.md](../CONTRIBUTING.md)** - How to contribute to the project

### Technical Documentation
- **[../PROJECT_SUMMARY.md](../PROJECT_SUMMARY.md)** - Technical deep-dive and architecture
- **[../FINAL_REPORT.md](../FINAL_REPORT.md)** - Project completion report

## Quick Links

### Getting Started
1. Read the [QUICKSTART.md](../QUICKSTART.md)
2. Review the wiring connections in [README.md](../README.md#wiring-connections)
3. Follow the [setup instructions](../README.md#software-installation)

### Development
1. Review [PROJECT_SUMMARY.md](../PROJECT_SUMMARY.md) for architecture
2. Check [test documentation](../tests/README.md)
3. Read [CONTRIBUTING.md](../CONTRIBUTING.md) guidelines

### Data Analysis
1. See [session management](../data/sessions/README.md)
2. Review [analysis examples](../README.md#analysis-examples)
3. Check [performance metrics](../README.md#performance-tips)

## Diagrams

### System Overview
The system architecture diagram shows:
- Hardware layer (sensors and power)
- Raspberry Pi controller
- Software components (logger, dashboard, analysis)
- Data storage and export

### Wiring Diagram
Detailed pin connections:
- **MPU6050:** I2C (GPIO 2/3)
- **NEO-6M GPS:** UART (GPIO 14/15)
- **DS18B20 (×5):** 1-Wire (GPIO 4)
- **Power:** 12V→5V USB converter

### Dashboard
Features shown:
- Real-time RPM, speed, throttle gauges
- G-force displays (longitudinal, lateral, total)
- Temperature monitoring (oil, intake, brake, trans)
- GPS status and satellite count
- Connection status indicators

## API Documentation

### Sensor Interfaces

#### OBD-II (src/sensors/obd.py)
```python
obd = OBDInterface(config, simulation_mode=False)
obd.connect()
data = obd.read_all_pids()  # Returns dict of PIDs
```

#### Accelerometer (src/sensors/accelerometer.py)
```python
accel = Accelerometer(config, simulation_mode=False)
accel.connect()
g_forces = accel.read_g_forces()  # Returns dict with g-forces
```

#### GPS (src/sensors/gps.py)
```python
gps = GPS(config, simulation_mode=False)
gps.connect()
position = gps.read()  # Returns dict with lat/lon/speed
```

#### Temperature (src/sensors/temperature.py)
```python
temp = TemperatureSensors(config, simulation_mode=False)
temp.connect()
temps = temp.read_all()  # Returns dict of temperatures
```

### Analysis Tools

#### Performance Analyzer (src/analysis/performance.py)
```python
analyzer = PerformanceAnalyzer(session_dir, vehicle_config)
report = analyzer.generate_report()
zero_to_sixty = analyzer.calculate_zero_to_sixty()
```

#### Data Visualizer (src/analysis/visualization.py)
```python
viz = DataVisualizer(session_dir)
viz.create_all_plots()
viz.plot_gps_track(save=True)
```

#### Session Manager (src/analysis/session.py)
```python
manager = SessionManager()
sessions = manager.list_sessions()
data = manager.load_session(session_name)
```

## Configuration Files

### Vehicle Config (config/vehicle_config.json)
- Vehicle specifications
- Weight and dimensions
- Engine parameters
- Transmission ratios
- Aerodynamic properties

### Sensor Config (config/sensor_config.json)
- OBD-II PID lists
- Accelerometer calibration
- GPS settings
- Temperature sensor mappings
- Threshold values

### System Config (config/system_config.json)
- Sampling rates
- Buffer sizes
- Dashboard settings
- Logging configuration
- Data retention policies

## Troubleshooting

Common issues and solutions are documented in:
- [README.md - Troubleshooting](../README.md#troubleshooting)
- [Log file documentation](../logs/README.md)
- [Test documentation](../tests/README.md)

## Additional Resources

### External Links
- [Raspberry Pi Documentation](https://www.raspberrypi.org/documentation/)
- [python-obd Documentation](https://python-obd.readthedocs.io/)
- [MPU6050 Datasheet](https://invensense.tdk.com/products/motion-tracking/6-axis/mpu-6050/)
- [DS18B20 Datasheet](https://datasheets.maximintegrated.com/en/ds/DS18B20.pdf)

### Related Projects
- Vehicle telemetry systems
- Track day data acquisition
- Performance analysis tools
- Automotive data logging

## Updates and Changelog

See [README.md - Changelog](../README.md#changelog) for version history.

## License

This project is licensed under the MIT License - see [LICENSE](../LICENSE) file for details.

---

**Last Updated:** December 2025
**Version:** 1.0.0
