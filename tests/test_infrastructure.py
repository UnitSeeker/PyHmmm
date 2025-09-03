"""
Validation tests to verify the testing infrastructure is set up correctly.
"""
import pytest
import sys
from pathlib import Path


def test_pytest_working():
    """Test that pytest is working correctly."""
    assert True


def test_python_version():
    """Test that we're running on a supported Python version."""
    assert sys.version_info >= (3, 8)


def test_project_structure():
    """Test that the project structure is correct."""
    project_root = Path(__file__).parent.parent
    
    # Check that main package exists
    assert (project_root / "havoc").exists()
    assert (project_root / "havoc" / "__init__.py").exists()
    
    # Check that test directories exist
    assert (project_root / "tests").exists()
    assert (project_root / "tests" / "unit").exists()
    assert (project_root / "tests" / "integration").exists()


def test_fixtures_available(temp_dir, mock_config, sample_data):
    """Test that common fixtures are available and working."""
    # Test temp_dir fixture
    assert temp_dir.exists()
    assert temp_dir.is_dir()
    
    # Test mock_config fixture
    assert hasattr(mock_config, 'debug')
    assert hasattr(mock_config, 'testing')
    
    # Test sample_data fixture
    assert isinstance(sample_data, dict)
    assert "test_string" in sample_data


@pytest.mark.unit
def test_unit_marker():
    """Test that unit test marker works."""
    assert True


@pytest.mark.integration
def test_integration_marker():
    """Test that integration test marker works."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test that slow test marker works."""
    assert True


class TestInfrastructure:
    """Test class to verify class-based test discovery."""
    
    def test_class_based_discovery(self):
        """Test that class-based test discovery works."""
        assert True
    
    def test_method_with_fixture(self, sample_data):
        """Test that fixtures work in class methods."""
        assert sample_data["test_number"] == 42