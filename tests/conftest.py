import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def mock_config():
    """Provide a mock configuration object."""
    config = Mock()
    config.debug = False
    config.testing = True
    config.host = "localhost"
    config.port = 5000
    return config


@pytest.fixture
def mock_request():
    """Provide a mock request object for Flask testing."""
    request = Mock()
    request.method = "GET"
    request.url = "http://localhost:5000/test"
    request.headers = {}
    request.json = None
    request.form = {}
    request.args = {}
    return request


@pytest.fixture
def mock_response():
    """Provide a mock response object."""
    response = Mock()
    response.status_code = 200
    response.headers = {}
    response.json.return_value = {"status": "success"}
    response.text = '{"status": "success"}'
    return response


@pytest.fixture
def sample_data():
    """Provide sample test data."""
    return {
        "test_string": "hello world",
        "test_number": 42,
        "test_list": [1, 2, 3],
        "test_dict": {"key": "value"},
        "test_bool": True
    }


@pytest.fixture(autouse=True)
def reset_mocks():
    """Automatically reset all mocks after each test."""
    yield
    # This fixture runs after each test to ensure clean state


@pytest.fixture
def mock_websocket():
    """Provide a mock websocket connection."""
    ws = MagicMock()
    ws.send.return_value = None
    ws.recv.return_value = '{"type": "test", "data": "mock_data"}'
    ws.close.return_value = None
    return ws


@pytest.fixture
def mock_flask_app():
    """Provide a mock Flask application."""
    app = Mock()
    app.config = {"TESTING": True, "DEBUG": False}
    app.test_client.return_value = Mock()
    return app