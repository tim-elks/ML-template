"""Configuration management for the ML template."""

from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class ModelConfig(BaseModel):
    """Model configuration."""

    name: str = "default_model"
    version: str = "1.0.0"
    parameters: dict[str, Any] = Field(default_factory=dict)


class DataConfig(BaseModel):
    """Data configuration."""

    raw_data_path: Path = Path("data/raw")
    processed_data_path: Path = Path("data/processed")
    external_data_path: Path = Path("data/external")


class MLflowConfig(BaseModel):
    """MLflow configuration."""

    tracking_uri: str = "http://localhost:5000"
    experiment_name: str = "default"
    enabled: bool = False


class Config(BaseSettings):
    """Main application configuration."""

    # Application settings
    app_name: str = Field(default="ml-template", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    debug: bool = Field(default=False, alias="DEBUG")

    # Paths
    model_path: Path = Field(default=Path("models"), alias="MODEL_PATH")
    data_path: Path = Field(default=Path("data"), alias="DATA_PATH")

    # Data configuration
    data: DataConfig = Field(default_factory=DataConfig)

    # Model configuration
    model: ModelConfig = Field(default_factory=ModelConfig)

    # MLflow configuration
    mlflow: MLflowConfig = Field(default_factory=MLflowConfig)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


def load_config() -> Config:
    """Load configuration from environment and .env file.

    Returns:
        Config instance with loaded settings.

    Example:
        >>> config = load_config()
        >>> print(config.app_name)
        ml-template
    """
    return Config()


def get_project_root() -> Path:
    """Get the project root directory.

    Returns:
        Path to project root directory.
    """
    return Path(__file__).parent.parent.parent


def setup_directories(config: Config) -> None:
    """Create necessary directories if they don't exist.

    Args:
        config: Configuration instance.
    """
    directories = [
        config.model_path,
        config.data_path,
        config.data.raw_data_path,
        config.data.processed_data_path,
        config.data.external_data_path,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
