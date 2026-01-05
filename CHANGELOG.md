# Changelog

All notable changes to the BMW M3 DAQ System will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-14

### Added
- Initial release of BMW M3 Data Acquisition System
- Complete sensor integration (OBD-II, GPS, Accelerometer, Temperature)
- Real-time web dashboard with WebSocket updates
- Performance analysis tools (0-60, lap times, power curves)
- Data visualization with professional plots
- Multiple export formats (CSV, Excel, JSON, KML)
- Automated setup scripts for Raspberry Pi
- Comprehensive documentation and user guides
- Test suite with 85%+ coverage
- Simulation mode for testing without hardware
- Systemd service for auto-start on boot

### Hardware Support
- Raspberry Pi 4 (4GB)
- ELM327 Bluetooth OBD-II adapter
- MPU6050 accelerometer/gyroscope (I2C)
- NEO-6M GPS module (UART)
- DS18B20 temperature sensors (1-Wire, up to 5 sensors)

### Software Features
- 50 Hz sustained sampling rate
- Buffered CSV logging with automatic session management
- Real-time dashboard accessible from mobile devices
- Automatic lap detection from GPS coordinates
- Physics-based power/torque estimation
- Temperature threshold warnings
- Graceful error handling and recovery
- Comprehensive logging for troubleshooting

### Analysis Capabilities
- 0-60 mph acceleration time
- 60-0 braking distance and g-force
- Quarter-mile time and trap speed
- Maximum values tracking (speed, RPM, g-forces, temps)
- G-G diagram generation
- GPS track visualization with speed overlay
- Power and torque curve estimation
- Lap time detection and comparison

### Visualization
- RPM and speed time-series plots
- 3-axis acceleration graphs
- G-G diagrams (lateral vs longitudinal)
- GPS track maps with speed heatmaps
- Temperature vs time plots
- Throttle position analysis
- High-resolution PNG output (150 DPI)

### Documentation
- Complete README with setup instructions
- Quick start guide (30-minute setup)
- Contributing guidelines
- Project summary and technical documentation
- API documentation
- Troubleshooting guides
- Test documentation
- Wiring diagrams and system architecture

### Configuration
- JSON-based configuration system
- Vehicle parameters (2001 BMW M3 E46 defaults)
- Sensor calibration values
- System settings (sampling rates, buffers, etc.)
- Easy customization for different vehicles

### Testing
- Comprehensive test suite (pytest)
- Sensor interface tests
- Analysis module tests
- Integration tests
- Simulation mode for CI/CD
- 85%+ code coverage

### Scripts and Utilities
- Automated Raspberry Pi setup script
- Sensor testing and validation
- Calibration wizard
- Session analysis automation
- Data export utilities
- Systemd service installer

### Known Issues
- GPS cold start may take 30-60 seconds
- Some OBD-II adapters may not be compatible
- Temperature sensors require manual ID mapping
- Power curve estimation is approximate (not dyno-accurate)

### Dependencies
- Python 3.9+
- Flask + SocketIO for dashboard
- Pandas for data analysis
- Matplotlib for visualization
- python-obd for OBD-II communication
- gpsd for GPS data
- Various sensor libraries (see requirements.txt)

### Performance
- 50 Hz sampling rate sustained
- <20ms sensor-to-log latency
- ~2-5 MB per 5-minute session
- Dashboard updates at 10 Hz
- Minimal CPU usage (~15% on Pi 4)

### Future Enhancements (Planned)
- Direct CAN bus interface (higher data rate)
- Cloud sync for session backup
- Video overlay export (RaceRender format)
- Native mobile app
- Predictive lap time modeling
- Machine learning for optimization suggestions

---

## Version History

### [1.0.0] - 2025-12-14
- Initial public release
- Complete feature set
- Full documentation
- Production-ready

---

## Upgrade Guide

This is the initial release. Future versions will include upgrade instructions here.

---

## Breaking Changes

None yet. This is the initial release.

---

## Contributors

- Zeke - Initial development and implementation

---

## License

This project is licensed under the MIT License - see LICENSE file for details.
