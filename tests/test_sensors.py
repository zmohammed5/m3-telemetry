"""
Unit tests for sensor modules

Run with: pytest tests/test_sensors.py
"""

import pytest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from sensors import OBDInterface, Accelerometer, GPS, TemperatureSensors


class TestOBDInterface:
    """Test OBD-II interface in simulation mode."""

    def test_connection(self):
        """Test OBD connection."""
        config = {
            'connection_timeout_seconds': 10,
            'fast_pids': ['RPM', 'SPEED'],
            'slow_pids': ['COOLANT_TEMP']
        }
        obd = OBDInterface(config, simulation_mode=True)
        assert obd.connect() == True
        assert obd.is_connected() == True

    def test_read_pid(self):
        """Test reading individual PID."""
        config = {'fast_pids': ['RPM'], 'slow_pids': []}
        obd = OBDInterface(config, simulation_mode=True)
        obd.connect()

        rpm = obd.read_pid('RPM')
        assert rpm is not None
        assert rpm >= 800
        assert rpm <= 8000

    def test_read_all_pids(self):
        """Test reading all configured PIDs."""
        config = {
            'fast_pids': ['RPM', 'SPEED', 'THROTTLE_POS'],
            'slow_pids': ['COOLANT_TEMP']
        }
        obd = OBDInterface(config, simulation_mode=True)
        obd.connect()

        data = obd.read_all_pids()
        assert 'RPM' in data
        assert 'SPEED' in data
        assert 'THROTTLE_POS' in data
        assert 'COOLANT_TEMP' in data


class TestAccelerometer:
    """Test accelerometer interface in simulation mode."""

    def test_connection(self):
        """Test accelerometer connection."""
        config = {
            'accel_range_g': 4,
            'sample_rate_hz': 50,
            'calibration': {}
        }
        accel = Accelerometer(config, simulation_mode=True)
        assert accel.connect() == True
        assert accel.is_connected() == True

    def test_read_g_forces(self):
        """Test reading g-forces."""
        config = {'accel_range_g': 4, 'calibration': {}}
        accel = Accelerometer(config, simulation_mode=True)
        accel.connect()

        g_forces = accel.read_g_forces()
        assert 'longitudinal_g' in g_forces
        assert 'lateral_g' in g_forces
        assert 'vertical_g' in g_forces
        assert 'total_g' in g_forces

        # Check reasonable ranges
        assert abs(g_forces['longitudinal_g']) < 2.0
        assert abs(g_forces['lateral_g']) < 2.0
        assert g_forces['total_g'] >= 0

    def test_read_all(self):
        """Test reading all accelerometer data."""
        config = {'accel_range_g': 4, 'calibration': {}}
        accel = Accelerometer(config, simulation_mode=True)
        accel.connect()

        data = accel.read_all()
        assert 'longitudinal_g' in data
        assert 'pitch_deg' in data
        assert 'roll_deg' in data


class TestGPS:
    """Test GPS interface in simulation mode."""

    def test_connection(self):
        """Test GPS connection."""
        config = {
            'min_satellites': 4,
            'coordinate_offset': {}
        }
        gps = GPS(config, simulation_mode=True)
        assert gps.connect() == True
        assert gps.is_connected() == True

    def test_read(self):
        """Test reading GPS data."""
        config = {'min_satellites': 4, 'coordinate_offset': {}}
        gps = GPS(config, simulation_mode=True)
        gps.connect()

        data = gps.read()
        assert 'latitude' in data
        assert 'longitude' in data
        assert 'speed_mph' in data
        assert 'satellites' in data
        assert data['valid'] == True

    def test_calculate_distance(self):
        """Test distance calculation."""
        config = {'min_satellites': 4, 'coordinate_offset': {}}
        gps = GPS(config, simulation_mode=True)

        # Distance between two points (approximately 111 km apart)
        lat1, lon1 = 0.0, 0.0
        lat2, lon2 = 1.0, 0.0

        distance = gps.calculate_distance(lat1, lon1, lat2, lon2)
        assert distance > 110000  # ~111 km in meters
        assert distance < 112000


class TestTemperatureSensors:
    """Test temperature sensors in simulation mode."""

    def test_connection(self):
        """Test temperature sensor connection."""
        config = {
            'sensors': {
                '28-000000000001': {'name': 'test', 'location': 'test'}
            }
        }
        temp = TemperatureSensors(config, simulation_mode=True)
        assert temp.connect() == True
        assert temp.is_connected() == True

    def test_read_all(self):
        """Test reading all temperature sensors."""
        config = {
            'sensors': {
                '28-000000000001': {
                    'name': 'engine_oil',
                    'location': 'Test',
                    'warning_threshold_f': 280,
                    'critical_threshold_f': 300
                }
            }
        }
        temp = TemperatureSensors(config, simulation_mode=True)
        temp.connect()

        temps = temp.read_all()
        assert 'engine_oil' in temps
        assert temps['engine_oil'] is not None
        assert temps['engine_oil'] > 0
        assert temps['engine_oil'] < 500

    def test_check_thresholds(self):
        """Test threshold checking."""
        config = {
            'sensors': {
                '28-000000000001': {
                    'name': 'test_sensor',
                    'location': 'Test',
                    'warning_threshold_f': 200,
                    'critical_threshold_f': 250
                }
            }
        }
        temp = TemperatureSensors(config, simulation_mode=True)
        temp.connect()

        alerts = temp.check_thresholds()
        assert 'warnings' in alerts
        assert 'critical' in alerts
        assert isinstance(alerts['warnings'], list)
        assert isinstance(alerts['critical'], list)


class TestIntegration:
    """Integration tests for multiple sensors."""

    def test_all_sensors_simultaneous(self):
        """Test reading from all sensors simultaneously."""
        # OBD
        obd = OBDInterface({'fast_pids': ['RPM'], 'slow_pids': []}, simulation_mode=True)
        obd.connect()

        # Accelerometer
        accel = Accelerometer({'accel_range_g': 4, 'calibration': {}}, simulation_mode=True)
        accel.connect()

        # GPS
        gps = GPS({'min_satellites': 4, 'coordinate_offset': {}}, simulation_mode=True)
        gps.connect()

        # Temperature
        temp = TemperatureSensors({
            'sensors': {'28-000000000001': {'name': 'test', 'location': 'test'}}
        }, simulation_mode=True)
        temp.connect()

        # Read all
        obd_data = obd.read_all_pids()
        accel_data = accel.read_all()
        gps_data = gps.read()
        temp_data = temp.read_all()

        # Verify all returned data
        assert len(obd_data) > 0
        assert len(accel_data) > 0
        assert len(gps_data) > 0
        assert len(temp_data) > 0


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
