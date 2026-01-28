"""Pytest configuration and fixtures."""

import numpy as np
import pytest


@pytest.fixture
def sample_data() -> dict[str, np.ndarray]:
    """Generate sample data for testing.

    Returns:
        Dictionary containing X_train, y_train, X_test, y_test.
    """
    np.random.seed(42)
    return {
        "X_train": np.random.rand(100, 10),
        "y_train": np.random.randint(0, 2, 100),
        "X_test": np.random.rand(20, 10),
        "y_test": np.random.randint(0, 2, 20),
    }


@pytest.fixture
def sample_config_dict() -> dict[str, str]:
    """Sample configuration dictionary.

    Returns:
        Dictionary with sample configuration values.
    """
    return {
        "app_name": "test-app",
        "app_env": "testing",
        "log_level": "DEBUG",
    }


@pytest.fixture(autouse=True)
def reset_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Reset environment variables before each test.

    Args:
        monkeypatch: Pytest monkeypatch fixture.
    """
    # Clear any test-related environment variables
    env_vars = ["APP_NAME", "APP_ENV", "LOG_LEVEL", "DEBUG"]
    for var in env_vars:
        monkeypatch.delenv(var, raising=False)
