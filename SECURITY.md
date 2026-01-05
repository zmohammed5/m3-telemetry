# Security Policy

## Supported Versions

The following versions of BMW M3 DAQ System are currently being supported with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We take the security of the BMW M3 DAQ System seriously. If you discover a security vulnerability, please report it responsibly.

### How to Report

**Please do not open public GitHub issues for security vulnerabilities.**

Instead, please report security vulnerabilities by creating a private security advisory or by contacting the maintainers directly.

### What to Include

When reporting a vulnerability, please include:

1. **Description**: A clear description of the vulnerability
2. **Impact**: The potential impact of the vulnerability
3. **Reproduction Steps**: Detailed steps to reproduce the issue
4. **Affected Components**: Which parts of the system are affected
5. **Suggested Fix**: If you have ideas for a fix (optional)
6. **Environment**: Hardware and software configuration details

### Response Timeline

- **Initial Response**: Within 48 hours of report
- **Triage**: Within 1 week
- **Fix Development**: Depends on severity
  - Critical: Within 2 weeks
  - High: Within 4 weeks
  - Medium: Within 8 weeks
  - Low: Next regular release
- **Public Disclosure**: After fix is released and users have had time to update

### Security Considerations

#### Hardware Security

- **OBD-II Connection**: The system reads from the vehicle's OBD-II port. Ensure your ELM327 adapter is from a trusted source.
- **Physical Access**: The Raspberry Pi should be physically secured to prevent tampering.
- **Power Supply**: Use properly rated power supplies to prevent electrical issues.

#### Network Security

- **Dashboard Access**: The web dashboard runs on the local network. Use strong Wi-Fi passwords.
- **No Authentication**: The current version does not include authentication. Consider using a firewall or VPN if exposing the dashboard.
- **Bluetooth**: Ensure Bluetooth pairing is done in a secure environment.

#### Data Privacy

- **GPS Data**: The system stores precise GPS coordinates. Secure the data directory appropriately.
- **Session Data**: All sensor data is stored locally. Consider encrypting sensitive session data.
- **No Cloud Upload**: By default, no data is sent to external services.

#### Code Security

- **Dependencies**: Regularly update dependencies to get security patches
- **Input Validation**: All sensor inputs are validated before processing
- **File Permissions**: Ensure proper file permissions on data and log directories

### Known Security Limitations

1. **No Built-in Authentication**: The web dashboard does not require login credentials
2. **Unencrypted Storage**: Session data is stored in plain text CSV/JSON files
3. **Local Network Only**: Dashboard is designed for local network access only
4. **No HTTPS**: Web dashboard uses HTTP (not HTTPS) by default
5. **Root Permissions**: Some sensor operations may require root/sudo access

### Security Best Practices

When deploying the BMW M3 DAQ System:

1. **Network Isolation**: Keep the Raspberry Pi on a separate network or VLAN
2. **Regular Updates**: Keep the OS and Python packages updated
3. **Backup Data**: Regularly backup session data to prevent loss
4. **Monitor Logs**: Review system logs for unusual activity
5. **Disable Unused Services**: Disable SSH or other services when not needed
6. **Physical Security**: Secure the hardware in the vehicle to prevent theft

### Scope

This security policy applies to:

- All code in this repository
- Official releases and distributions
- Dependencies managed by requirements.txt

It does not cover:

- Third-party hardware (ELM327 adapters, sensors)
- Operating system vulnerabilities
- User-modified code or configurations

### Credit

If you responsibly disclose a security vulnerability, we will:

- Acknowledge your contribution in the CHANGELOG
- Credit you in the security advisory (if desired)
- Work with you to ensure the issue is properly addressed

Thank you for helping keep the BMW M3 DAQ System secure!
