"""Unit tests for configuration module."""

from pathlib import Path

import pytest

from ml_template.config import Config, DataConfig, ModelConfig, load_config, setup_directories


@pytest.mark.unit
class TestModelConfig:
    """Tests for ModelConfig class."""

    def test_default_values(self) -> None:
        """Test ModelConfig default values."""
        config = ModelConfig()
        assert config.name == "default_model"
        assert config.version == "1.0.0"
        assert config.parameters == {}

    def test_custom_values(self) -> None:
        """Test ModelConfig with custom values."""
        config = ModelConfig(
            name="custom_model",
            version="2.0.0",
            parameters={"param1": 1, "param2": "value"},
        )
        assert config.name == "custom_model"
        assert config.version == "2.0.0"
        assert config.parameters["param1"] == 1


@pytest.mark.unit
class TestDataConfig:
    """Tests for DataConfig class."""

    def test_default_paths(self) -> None:
        """Test DataConfig default paths."""
        config = DataConfig()
        assert config.raw_data_path == Path("data/raw")
        assert config.processed_data_path == Path("data/processed")
        assert config.external_data_path == Path("data/external")


@pytest.mark.unit
class TestConfig:
    """Tests for Config class."""

    def test_default_config(self) -> None:
        """Test Config with default values."""
        config = Config()
        assert config.app_name == "ml-template"
        assert config.app_env == "development"
        assert config.log_level == "INFO"
        assert config.debug is False

    def test_config_from_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test Config loading from environment variables."""
        monkeypatch.setenv("APP_NAME", "test-app")
        monkeypatch.setenv("APP_ENV", "testing")
        monkeypatch.setenv("LOG_LEVEL", "DEBUG")

        config = Config()
        assert config.app_name == "test-app"
        assert config.app_env == "testing"
        assert config.log_level == "DEBUG"

    def test_paths_configuration(self) -> None:
        """Test path configuration."""
        config = Config()
        assert isinstance(config.model_path, Path)
        assert isinstance(config.data_path, Path)


@pytest.mark.unit
def test_load_config() -> None:
    """Test load_config function."""
    config = load_config()
    assert isinstance(config, Config)
    assert config.app_name is not None


@pytest.mark.unit
def test_setup_directories(tmp_path: Path) -> None:
    """Test directory setup."""
    config = Config()
    config.model_path = tmp_path / "models"
    config.data_path = tmp_path / "data"
    config.data.raw_data_path = tmp_path / "data" / "raw"
    config.data.processed_data_path = tmp_path / "data" / "processed"
    config.data.external_data_path = tmp_path / "data" / "external"

    setup_directories(config)

    assert config.model_path.exists()
    assert config.data_path.exists()
    assert config.data.raw_data_path.exists()
    assert config.data.processed_data_path.exists()
    assert config.data.external_data_path.exists()
