# Configuration

The ML Template uses a flexible configuration system based on Pydantic for type-safe settings management.

## Configuration Sources

Configuration can be loaded from:

1. **Environment variables** (highest priority)
2. **`.env` file** (medium priority)
3. **Default values** (lowest priority)

## Configuration Structure

### Main Config

```python
from ml_template.config import load_config

config = load_config()
```

Available settings:

| Setting | Environment Variable | Default | Description |
|---------|---------------------|---------|-------------|
| `app_name` | `APP_NAME` | `"ml-template"` | Application name |
| `app_env` | `APP_ENV` | `"development"` | Environment (development/staging/production) |
| `log_level` | `LOG_LEVEL` | `"INFO"` | Logging level |
| `debug` | `DEBUG` | `False` | Debug mode flag |
| `model_path` | `MODEL_PATH` | `Path("models")` | Model storage directory |
| `data_path` | `DATA_PATH` | `Path("data")` | Data directory |

### Data Config

Data-related configuration:

```python
config.data.raw_data_path      # data/raw
config.data.processed_data_path # data/processed
config.data.external_data_path  # data/external
```

### Model Config

Model-specific settings:

```python
config.model.name       # Model name
config.model.version    # Model version
config.model.parameters # Model hyperparameters dict
```

### MLflow Config

MLflow experiment tracking configuration:

```python
config.mlflow.tracking_uri    # MLflow server URI
config.mlflow.experiment_name # Experiment name
config.mlflow.enabled         # Enable/disable MLflow
```

## Using Environment Variables

### .env File

Create a `.env` file in the project root:

```bash
# Application
APP_NAME=my-ml-project
APP_ENV=production
LOG_LEVEL=WARNING
DEBUG=false

# Paths
MODEL_PATH=models/
DATA_PATH=data/

# MLflow
MLFLOW_TRACKING_URI=http://mlflow-server:5000
```

### Environment Variables

Set environment variables directly:

```bash
export APP_ENV=production
export LOG_LEVEL=ERROR
python -m ml_template
```

## Configuration Examples

### Basic Usage

```python
from ml_template.config import load_config

# Load configuration
config = load_config()

# Access settings
print(f"Running {config.app_name}")
print(f"Environment: {config.app_env}")
print(f"Debug mode: {config.debug}")
```

### Custom Configuration

```python
from ml_template.config import Config, ModelConfig

# Create custom config
model_config = ModelConfig(
    name="random_forest",
    version="2.0.0",
    parameters={
        "n_estimators": 100,
        "max_depth": 10,
        "random_state": 42
    }
)

# Use in your code
config = load_config()
config.model = model_config
```

### Directory Setup

```python
from ml_template.config import load_config, setup_directories

# Load config and create directories
config = load_config()
setup_directories(config)

# Directories are now created:
# - models/
# - data/
# - data/raw/
# - data/processed/
# - data/external/
```

## Configuration Validation

Pydantic automatically validates configuration:

```python
from ml_template.config import Config

# This will raise a validation error
try:
    config = Config(log_level="INVALID")
except ValueError as e:
    print(f"Invalid config: {e}")

# Valid log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
config = Config(log_level="DEBUG")
```

## Environment-Specific Configs

### Development

```bash
APP_ENV=development
LOG_LEVEL=DEBUG
DEBUG=true
MLFLOW_TRACKING_URI=http://localhost:5000
```

### Production

```bash
APP_ENV=production
LOG_LEVEL=WARNING
DEBUG=false
MLFLOW_TRACKING_URI=https://mlflow.company.com
```

## Best Practices

1. **Never commit `.env` files** - They may contain secrets
2. **Use `.env.example`** - Provide a template for configuration
3. **Validate early** - Load config at application startup
4. **Environment-specific settings** - Use different configs per environment
5. **Secrets management** - Use proper secret management tools in production

## API Reference

For detailed API documentation, see [Config API](../api/config.md).
