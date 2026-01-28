# ML Template Documentation

Welcome to the ML Template documentation! This is a comprehensive Python project template designed for machine learning projects with production-ready configurations.

## Quick Links

- [Getting Started](user-guide/getting-started.md)
- [API Reference](api/config.md)
- [Tutorials](tutorials/basic-example.md)
- [Contributing](contributing.md)

## Features

### 🚀 Modern Python Development

- **Python 3.9+**: Using modern Python features
- **Type Hints**: Full type annotations with mypy
- **Code Quality**: Ruff for linting and formatting
- **Testing**: pytest with coverage reporting

### 📦 Package Management

- **pyproject.toml**: Modern Python packaging
- **Dependency Groups**: Separate dev, ml, and docs dependencies
- **Virtual Environments**: Isolated dependencies

### 🧪 Testing & Quality

- **pytest**: Comprehensive test framework
- **Coverage**: Track code coverage with reports
- **Pre-commit Hooks**: Automated code quality checks
- **CI/CD**: GitHub Actions workflow

### 📚 Documentation

- **MkDocs Material**: Beautiful documentation site
- **API Documentation**: Auto-generated from docstrings
- **Tutorials**: Step-by-step guides

### 🐳 Docker Support

- **Multi-stage Builds**: Optimized production images
- **Docker Compose**: Multi-service orchestration
- **Development Environment**: Hot-reload development setup

### 📊 ML Features

- **MLflow**: Experiment tracking and model registry
- **Jupyter**: Interactive development notebooks
- **Data Management**: Organized data directories
- **Model Versioning**: Best practices for model storage

## Project Structure

```
ml-template/
├── src/
│   └── ml_template/          # Main package
│       ├── __init__.py
│       ├── __main__.py       # CLI entry point
│       ├── config.py         # Configuration management
│       ├── core/             # Core business logic
│       │   └── models.py
│       └── utils/            # Utility functions
│           └── helpers.py
├── tests/
│   ├── unit/                 # Unit tests
│   ├── integration/          # Integration tests
│   └── performance/          # Performance tests
├── docs/                     # Documentation source
├── notebooks/                # Jupyter notebooks
├── scripts/                  # Utility scripts
├── data/                     # Data directories
├── models/                   # Trained models
├── docker/                   # Docker configurations
└── pyproject.toml            # Project configuration
```

## Getting Started

### Installation

```bash
# Clone the repository
git clone https://github.com/username/ml-template.git
cd ml-template

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install package
pip install -e ".[dev,ml,docs]"
```

### Quick Example

```python
from ml_template import load_config
from ml_template.core.models import ExampleModel

# Load configuration
config = load_config()

# Create and use model
model = ExampleModel(name="my_model")
```

## Next Steps

- Read the [Getting Started Guide](user-guide/getting-started.md)
- Explore [Tutorials](tutorials/basic-example.md)
- Check the [API Reference](api/config.md)
- Learn about [Contributing](contributing.md)
