"""
BMW M3 Data Acquisition System - Version Information
"""

__version__ = "1.0.0"
__author__ = "Zeke"
__license__ = "MIT"
__copyright__ = "Copyright 2024"

VERSION_INFO = {
    "major": 1,
    "minor": 0,
    "patch": 0,
    "release": "stable",
    "build": "20241028",
}


def get_version():
    """Get the full version string"""
    return __version__


def get_version_info():
    """Get detailed version information"""
    return VERSION_INFO


def get_version_tuple():
    """Get version as tuple (major, minor, patch)"""
    return (VERSION_INFO["major"], VERSION_INFO["minor"], VERSION_INFO["patch"])


if __name__ == "__main__":
    print(f"BMW M3 DAQ System v{__version__}")
    print(f"Build: {VERSION_INFO['build']}")
    print(f"Release: {VERSION_INFO['release']}")
