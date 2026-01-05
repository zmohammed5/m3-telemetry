# Support

Thank you for using the BMW M3 Data Acquisition System! This document provides information on how to get help with the project.

## Getting Help

### Documentation

Before seeking support, please check the following resources:

1. **[README.md](README.md)** - Overview and basic setup
2. **[QUICKSTART.md](QUICKSTART.md)** - 30-minute setup guide
3. **[docs/README.md](docs/README.md)** - Complete documentation index
4. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Technical deep-dive
5. **[FAQ](#frequently-asked-questions)** - Common questions (see below)

### Community Support

#### GitHub Issues

For bug reports, feature requests, and technical questions:

1. **Search Existing Issues**: Check if your question has already been answered
2. **Create a New Issue**: Use the appropriate issue template
   - [Bug Report](.github/ISSUE_TEMPLATE/bug_report.md) for problems
   - [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md) for ideas

#### GitHub Discussions

For general questions, project discussions, and sharing experiences:

- **Q&A**: Ask questions and get help from the community
- **Show and Tell**: Share your setup, data, or modifications
- **Ideas**: Discuss potential features before creating formal requests

### Response Time

This is a community-driven project. Response times may vary:

- **Bug Reports**: Usually within 3-5 business days
- **Feature Requests**: Reviewed monthly
- **General Questions**: Community-driven, varies

## Frequently Asked Questions

### Hardware Questions

**Q: Which Raspberry Pi models are supported?**
A: Currently, Raspberry Pi 4 (4GB) is officially supported. Pi 3B+ may work but is not tested. Pi 5 support is planned for v1.1.

**Q: My ELM327 adapter isn't connecting. What should I do?**
A:
1. Verify the adapter is properly paired via Bluetooth
2. Check the adapter is bound to `/dev/rfcomm0`
3. Try the simulation mode first to verify software works
4. Some cheap ELM327 clones may not be compatible

**Q: Can I use different sensors than those specified?**
A: The system is designed for the specific sensors mentioned. Different sensors would require code modifications.

**Q: How do I add more than 5 temperature sensors?**
A: Edit `config/sensor_config.json` and add sensor IDs. The code supports unlimited DS18B20 sensors on the 1-Wire bus.

### Software Questions

**Q: How do I install Python dependencies on Raspberry Pi?**
A: Run the automated setup script: `sudo bash scripts/setup.sh`

**Q: The dashboard won't load. What's wrong?**
A:
1. Verify Flask is running: `python3 src/dashboard/app.py`
2. Check your device is on the same network as the Pi
3. Access via Pi's IP address: `http://192.168.1.XXX:5000`

**Q: How do I analyze session data?**
A: Use the analysis script: `python3 scripts/analyze_session.py --session SESSION_ID`

**Q: Can I export data to other formats?**
A: Yes! The system exports to CSV, Excel, JSON, and KML (Google Earth).

### Performance Questions

**Q: What's the maximum sampling rate?**
A: 50 Hz sustained. Higher rates may be possible with CAN bus (planned for v1.2).

**Q: How much storage does a session use?**
A: Approximately 2-5 MB per 5 minutes, depending on sampling rate.

**Q: Can I use this on the street?**
A: The system will work, but it's designed and intended for track use only.

### Data Questions

**Q: How accurate is the 0-60 time?**
A: GPS-based timing is accurate to ±0.1s. OBD-II speed may have more lag.

**Q: Can I compare my lap times to others?**
A: Currently no, but community leaderboards are planned for v1.3.

**Q: How is horsepower calculated?**
A: Using physics (F=ma, P=Fv) based on acceleration and vehicle weight. Not dyno-accurate but useful for comparison.

### Troubleshooting

**Q: GPS takes forever to get a fix.**
A: GPS cold starts can take 30-60 seconds. Ensure clear sky view. Wait a few minutes.

**Q: I'm getting temperature sensor errors.**
A:
1. Verify sensors are connected with proper pull-up resistors
2. Run `python3 scripts/test_sensors.py` to diagnose
3. Check sensor IDs in `/sys/bus/w1/devices/`

**Q: The system crashes during data collection.**
A:
1. Check logs in `logs/daq_*.log`
2. Verify adequate power supply (3A minimum)
3. Ensure SD card has free space

**Q: OBD-II PIDs return no data.**
A: Some older vehicles may not support all PIDs. Check your vehicle's OBD-II capabilities.

## Reporting Bugs

When reporting bugs, please include:

1. **System Information**
   - Raspberry Pi model
   - OS version (`cat /etc/os-release`)
   - Python version (`python3 --version`)
   - DAQ version

2. **Hardware Configuration**
   - Sensor models
   - Wiring setup
   - Power supply specs

3. **Steps to Reproduce**
   - Exact commands run
   - Configuration settings
   - Expected vs actual behavior

4. **Logs**
   - Relevant log files from `logs/`
   - Error messages
   - Screenshots if applicable

5. **Data**
   - Sample session data (if relevant)
   - Configuration files

## Feature Requests

When requesting features, please include:

1. **Clear Description**: What you want to achieve
2. **Use Case**: When/why you need this feature
3. **Examples**: How other systems implement this
4. **Priority**: How important is this to you

See [ROADMAP.md](ROADMAP.md) for planned features.

## Contributing

Want to help improve the project?

1. Read [CONTRIBUTING.md](CONTRIBUTING.md)
2. Check [ROADMAP.md](ROADMAP.md) for planned work
3. Look for issues labeled `good first issue` or `help wanted`

## Security Issues

**Do not report security vulnerabilities via public GitHub issues.**

See [SECURITY.md](SECURITY.md) for responsible disclosure procedures.

## Code of Conduct

This project follows a [Code of Conduct](CODE_OF_CONDUCT.md). Please be respectful and professional in all interactions.

## Commercial Support

Currently, no commercial support is available. This is a community project maintained by volunteers.

## Useful Links

- **Project Repository**: <your-repo-url>
- **Documentation**: [docs/README.md](docs/README.md)
- **Issue Tracker**: <your-repo-url>/issues
- **Discussions**: <your-repo-url>/discussions
- **Changelog**: [CHANGELOG.md](CHANGELOG.md)

## Still Need Help?

If you've checked the documentation, searched issues, and still need help:

1. Create a [new GitHub issue](https://github.com/zmohammed5/bmw-m3-daq/issues/new/choose)
2. Be as specific as possible
3. Include all relevant information listed above
4. Be patient - responses may take a few days

Thank you for using the BMW M3 DAQ System!

---

**Last Updated**: December 2025
