# Getting Started

This guide will help you get started with the ML Template project.

## Prerequisites

Before you begin, ensure you have:

- Python 3.9 or higher installed
- pip package manager
- Git version control
- (Optional) Docker for containerized deployment

## Installation

### Basic Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/username/ml-template.git
   cd ml-template
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install the package**:
   ```bash
   pip install -e .
   ```

### Development Installation

For development work, install with all dependencies:

```bash
# Install with dev, ml, and docs dependencies
pip install -e ".[dev,ml,docs]"

# Install pre-commit hooks
pre-commit install
```

## Project Setup

### Environment Configuration

1. **Copy the example environment file**:
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` with your settings**:
   ```bash
   APP_NAME=ml-template
   APP_ENV=development
   LOG_LEVEL=INFO
   ```

### Directory Structure

The project will automatically create necessary directories:

- `data/raw/` - Raw, immutable data
- `data/processed/` - Cleaned, transformed data
- `data/external/` - External reference data
- `models/` - Trained model artifacts
- `logs/` - Application logs

## First Steps

### 1. Verify Installation

Run the application to verify everything is set up correctly:

```bash
python -m ml_template
```

You should see log messages indicating successful startup.

### 2. Run Tests

Ensure all tests pass:

```bash
pytest
```

### 3. Check Code Quality

Run linting and type checking:

```bash
# Run ruff linter
ruff check .

# Run type checking
mypy src
```

## Basic Usage

### Using the Configuration System

```python
from ml_template.config import load_config

# Load configuration from environment
config = load_config()

print(f"App: {config.app_name}")
print(f"Environment: {config.app_env}")
print(f"Log Level: {config.log_level}")
```

### Using Models

```python
import numpy as np
from ml_template.core.models import ExampleModel

# Create model
model = ExampleModel(name="my_model")

# Train model
X_train = np.random.rand(100, 10)
y_train = np.random.randint(0, 2, 100)
model.fit(X_train, y_train)

# Make predictions
X_test = np.random.rand(20, 10)
predictions = model.predict(X_test)
```

### Using Utilities

```python
from ml_template.utils.helpers import timer, load_json, save_json

# Time a function
@timer
def slow_function():
    return sum(i**2 for i in range(1000000))

result = slow_function()

# Work with JSON
data = {"key": "value", "number": 42}
save_json(data, "output.json")
loaded = load_json("output.json")
```

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/my-new-feature
```

### 2. Make Changes

Edit code and add tests for new functionality.

### 3. Run Quality Checks

```bash
# Format code
ruff format .

# Run linter
ruff check .

# Type check
mypy src

# Run tests
pytest
```

### 4. Commit Changes

```bash
git add .
git commit -m "Add new feature"
```

Pre-commit hooks will automatically run and check your code.

### 5. Push and Create PR

```bash
git push origin feature/my-new-feature
```

Then create a pull request on GitHub.

## Next Steps

- Learn about [Configuration](configuration.md)
- Follow the [Basic Example Tutorial](../tutorials/basic-example.md)
- Explore the [API Reference](../api/config.md)
- Set up [Docker](../tutorials/docker.md) for deployment
