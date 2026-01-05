"""
Unit tests for analysis modules

Run with: pytest tests/test_analysis.py
"""

import pytest
import sys
import pandas as pd
import numpy as np
from pathlib import Path
import tempfile
import shutil

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from analysis import PerformanceAnalyzer, DataVisualizer, SessionManager


@pytest.fixture
def sample_data():
    """Create sample session data for testing."""
    # Create temporary session directory
    temp_dir = tempfile.mkdtemp()
    session_dir = Path(temp_dir) / "test_session"
    session_dir.mkdir()

    # Generate sample data
    num_samples = 1000
    data = {
        'timestamp': [f"2024-01-01T00:00:{i:02d}" for i in range(num_samples)],
        'elapsed_time': np.arange(num_samples) * 0.02,  # 50 Hz
        'rpm': np.random.uniform(1000, 7000, num_samples),
        'speed_mph': np.random.uniform(0, 100, num_samples),
        'throttle_pos': np.random.uniform(0, 100, num_samples),
        'accel_long_g': np.random.uniform(-0.5, 0.5, num_samples),
        'accel_lat_g': np.random.uniform(-0.5, 0.5, num_samples),
        'accel_total_g': np.random.uniform(0, 1, num_samples),
        'gps_lat': np.random.uniform(33.9, 34.0, num_samples),
        'gps_lon': np.random.uniform(-117.4, -117.3, num_samples),
        'gps_valid': [True] * num_samples,
        'temp_oil_f': np.random.uniform(180, 220, num_samples),
    }

    df = pd.DataFrame(data)
    csv_path = session_dir / "data.csv"
    df.to_csv(csv_path, index=False)

    yield session_dir

    # Cleanup
    shutil.rmtree(temp_dir)


class TestPerformanceAnalyzer:
    """Test performance analysis functions."""

    def test_initialization(self, sample_data):
        """Test analyzer initialization."""
        analyzer = PerformanceAnalyzer(str(sample_data), {})
        assert analyzer.data is not None
        assert len(analyzer.data) == 1000

    def test_calculate_max_values(self, sample_data):
        """Test max values calculation."""
        analyzer = PerformanceAnalyzer(str(sample_data), {})
        max_vals = analyzer.calculate_max_values()

        assert 'max_speed_mph' in max_vals
        assert 'max_rpm' in max_vals
        assert max_vals['max_speed_mph'] > 0
        assert max_vals['max_rpm'] > 0

    def test_haversine_distance(self, sample_data):
        """Test GPS distance calculation."""
        analyzer = PerformanceAnalyzer(str(sample_data), {})

        # Known distance test
        distance = analyzer._haversine_distance(0, 0, 0, 1)
        assert distance > 110000  # ~111 km
        assert distance < 112000


class TestDataVisualizer:
    """Test data visualization functions."""

    def test_initialization(self, sample_data):
        """Test visualizer initialization."""
        viz = DataVisualizer(str(sample_data))
        assert viz.data is not None
        assert viz.plots_dir.exists()

    def test_plot_creation(self, sample_data):
        """Test that plots can be created."""
        viz = DataVisualizer(str(sample_data))

        # Create a simple plot
        plot_path = viz.plot_rpm_and_speed(save=True)
        assert plot_path is not None
        assert Path(plot_path).exists()

    def test_plot_acceleration(self, sample_data):
        """Test acceleration plot."""
        viz = DataVisualizer(str(sample_data))
        plot_path = viz.plot_acceleration(save=True)
        assert plot_path is not None
        assert Path(plot_path).exists()


class TestSessionManager:
    """Test session management functions."""

    def test_initialization(self):
        """Test session manager initialization."""
        with tempfile.TemporaryDirectory() as temp_dir:
            manager = SessionManager(temp_dir)
            assert manager.data_dir.exists()

    def test_list_sessions(self, sample_data):
        """Test listing sessions."""
        manager = SessionManager(str(sample_data.parent))
        sessions = manager.list_sessions()
        assert isinstance(sessions, list)
        assert len(sessions) >= 1

    def test_load_session(self, sample_data):
        """Test loading session data."""
        manager = SessionManager(str(sample_data.parent))
        data = manager.load_session(sample_data.name)
        assert data is not None
        assert isinstance(data, pd.DataFrame)
        assert len(data) == 1000


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
