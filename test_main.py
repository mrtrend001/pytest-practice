import pytest
from main import get_weather, is_prime, UserManager


def test_get_weather(mocker):
    mock_get = mocker.patch("main.requests.get")

    # Set return values
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"temperature": 25, "condition": "Sunny"}

    # Call function
    result = get_weather("San Francisco")

    # Assertions
    assert result == {"temperature": 25, "condition": "Sunny"}
    mock_get.assert_called_once_with("https://api.weather.com/v1/San Francisco")


def test_get_weather_error(mocker):
    mock_get = mocker.patch("main.requests.get")
    mock_get.return_value.status_code = 404

    with pytest.raises(ValueError, match="Could not fetch weather data"):
        get_weather("San Francisco")


@pytest.mark.parametrize("num, expected", [
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (17, True),
    (18, False),
    (19, True),
    (25, False),
])
def test_is_prime(num, expected):
    assert is_prime(num) == expected


@pytest.fixture
def user_manager():
    """Create a fresh instance of UserManager before each test."""
    return UserManager()


def test_add_user(user_manager):
    assert user_manager.add_user("john_doe", "john@example.com") is True
    assert user_manager.getuser("john_doe") == "john@example.com"


def test_add_duplicate_user(user_manager):
    user_manager.add_user("john_doe", "john@example.com")
    with pytest.raises(ValueError):
        user_manager.add_user("john_doe", "another@example.com")
