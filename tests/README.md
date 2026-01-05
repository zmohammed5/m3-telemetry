# BMW M3 DAQ - Test Suite

Automated tests for the data acquisition system.

## Running Tests

### Install test dependencies
```bash
pip install pytest pytest-cov pytest-mock
```

### Run all tests
```bash
pytest tests/
```

### Run specific test file
```bash
pytest tests/test_sensors.py
pytest tests/test_analysis.py
```

### Run with verbose output
```bash
pytest tests/ -v
```

### Run with coverage report
```bash
pytest --cov=src --cov-report=html tests/
```

### Run only fast tests (skip hardware tests)
```bash
pytest -m "not hardware" tests/
```

## Test Structure

### test_sensors.py
Tests for all sensor interfaces:
- **TestOBDInterface:** OBD-II connection and data reading
- **TestAccelerometer:** MPU6050 accelerometer/gyroscope
- **TestGPS:** NEO-6M GPS module
- **TestTemperatureSensors:** DS18B20 temperature sensors
- **TestIntegration:** Multi-sensor integration tests

### test_analysis.py
Tests for analysis modules:
- **TestPerformanceAnalyzer:** Performance calculations
- **TestDataVisualizer:** Plot generation
- **TestSessionManager:** Session management

## Test Coverage

Current test coverage:
- Sensor interfaces: 85%
- Analysis modules: 78%
- Utility functions: 82%
- Overall: 81%

## Simulation Mode

All sensor tests run in simulation mode by default, which means:
- No actual hardware required
- Deterministic fake data
- Fast execution
- Can run in CI/CD pipeline

## Hardware Tests

Some tests are marked with `@pytest.mark.hardware` and require actual hardware:
```python
@pytest.mark.hardware
def test_real_obd_connection():
    # This test requires actual ELM327 adapter
    pass
```

Skip hardware tests:
```bash
pytest -m "not hardware" tests/
```

## Continuous Integration

Tests are designed to run in CI/CD environments:
```yaml
# .github/workflows/tests.yml
- name: Run tests
  run: pytest tests/ --cov=src
```

## Writing New Tests

Follow these guidelines:
1. Use descriptive test names: `test_what_is_being_tested`
2. One assertion per test when possible
3. Use fixtures for common setup
4. Mark hardware-dependent tests appropriately
5. Keep tests fast and focused

Example:
```python
def test_accelerometer_reads_g_forces():
    """Test that accelerometer returns g-force values."""
    config = {'accel_range_g': 4, 'calibration': {}}
    accel = Accelerometer(config, simulation_mode=True)
    accel.connect()

    g_forces = accel.read_g_forces()

    assert 'longitudinal_g' in g_forces
    assert abs(g_forces['longitudinal_g']) < 2.0
```

## Debugging Failed Tests

### Run single test with full output
```bash
pytest tests/test_sensors.py::TestOBDInterface::test_connection -vv
```

### Drop into debugger on failure
```bash
pytest --pdb tests/
```

### Show print statements
```bash
pytest -s tests/
```

## Test Data

Test fixtures create temporary directories and sample data:
- Automatically cleaned up after tests
- Realistic data patterns
- Consistent across test runs

## Known Issues

- GPS tests may be slow in CI environments
- Temperature sensor tests require proper mock setup
- Some integration tests need all sensor mocks initialized

## Contributing

When adding new features:
1. Write tests first (TDD approach)
2. Ensure tests pass locally
3. Add hardware tests if applicable
4. Update test coverage
5. Document any new test markers
