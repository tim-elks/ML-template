# ML Template

[![CI/CD](https://github.com/username/ml-template/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/username/ml-template/actions)
[![codecov](https://codecov.io/gh/username/ml-template/branch/main/graph/badge.svg)](https://codecov.io/gh/username/ml-template)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

A comprehensive Python project template with ML capabilities, best practices, and production-ready configurations.

## Features

- 🚀 Modern Python packaging with `pyproject.toml`
- 🧪 Testing with pytest, coverage reports, and multiple test types
- 🔍 Code quality with ruff (linting + formatting) and mypy (type checking)
- 📚 Documentation with MkDocs Material
- 🐳 Docker support with compose for multi-service setups
- 🔄 CI/CD pipeline with GitHub Actions
- 📊 ML experiment tracking with MLflow (optional)
- 🎯 Pre-commit hooks for code quality
- 📈 Profiling utilities for performance analysis

## Project Structure

```
ml-template/
├── src/
│   └── ml_template/          # Main package
│       ├── __init__.py
│       ├── __main__.py       # CLI entry point
│       ├── config.py         # Configuration management
│       ├── core/             # Core business logic
│       └── utils/            # Utility functions
├── tests/
│   ├── unit/                 # Unit tests
│   ├── integration/          # Integration tests
│   ├── performance/          # Performance benchmarks
│   └── fixtures/             # Test fixtures and data
├── docs/                     # Documentation
├── notebooks/                # Jupyter notebooks
│   ├── exploratory/          # EDA notebooks
│   └── examples/             # Example notebooks
├── scripts/                  # Utility scripts
├── data/                     # Data directories
│   ├── raw/                  # Raw data
│   ├── processed/            # Processed data
│   └── external/             # External data
├── models/                   # Trained models
└── docker/                   # Docker configurations
```

## Installation

### Prerequisites

- Python 3.9 or higher
- pip or uv package manager
- (Optional) Docker for containerized deployment

### Basic Installation

```bash
# Clone the repository
git clone https://github.com/username/ml-template.git
cd ml-template

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install the package
pip install -e .
```

### Development Installation

```bash
# Install with all development dependencies
pip install -e ".[dev,ml,docs]"

# Install pre-commit hooks
pre-commit install
```

## Quick Start

### Basic Usage

```python
from ml_template import config
from ml_template.core.models import ExampleModel

# Load configuration
cfg = config.load_config()

# Use the package
model = ExampleModel(cfg)
results = model.run()
```

### Command Line Interface

```bash
# Run the main application
python -m ml_template

# Run with custom config
python -m ml_template --config path/to/config.yaml
```

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test types
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m "not slow"    # Skip slow tests

# Run tests in parallel
pytest -n auto
```

### Code Quality

```bash
# Run linting
ruff check .

# Auto-fix linting issues
ruff check --fix .

# Format code
ruff format .

# Type checking
mypy src

# Run all checks (via Makefile)
make lint format type-check
```

### Pre-commit Hooks

The project uses pre-commit hooks to ensure code quality:

```bash
# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

Hooks include:
- Trailing whitespace removal
- End-of-file fixer
- YAML validation
- Large file check
- Ruff linting and formatting
- MyPy type checking

### Profiling

Profile your code to identify performance bottlenecks:

```bash
# Profile a script
python scripts/profile.py your_function

# Or use the profiler in code
from ml_template.utils.profiler import profile

@profile
def your_function():
    # Your code here
    pass
```

## ML Features (Optional)

When working on ML projects, install ML dependencies:

```bash
pip install -e ".[ml]"
```

### MLflow Experiment Tracking

```python
import mlflow
from ml_template.config import load_config

cfg = load_config()

with mlflow.start_run():
    # Log parameters
    mlflow.log_params(cfg.model_params)

    # Train model
    model.fit(X_train, y_train)

    # Log metrics
    mlflow.log_metrics({"accuracy": score})

    # Log model
    mlflow.sklearn.log_model(model, "model")
```

### Data Version Control

Store large data files and models outside git:
- Use `data/raw/` for original datasets
- Use `data/processed/` for cleaned data
- Use `models/` for trained models
- Consider DVC for version control

## Documentation

Documentation is built with MkDocs Material:

```bash
# Serve locally
cd docs && mkdocs serve

# Build static site
mkdocs build

# Deploy to GitHub Pages
mkdocs gh-deploy
```

Access at: http://localhost:8000

## Docker

### Build and Run

```bash
# Build image
docker build -t ml-template:latest .

# Run container
docker run -p 8000:8000 ml-template:latest

# Or use docker-compose
docker-compose up
```

### Docker Compose Services

The `docker-compose.yml` includes:
- **app**: Main application service
- **mlflow**: MLflow tracking server (optional)
- **jupyter**: Jupyter notebook server (optional)

```bash
# Start all services
docker-compose up

# Start specific service
docker-compose up app

# Run in detached mode
docker-compose up -d
```

## CI/CD Pipeline

The project includes a GitHub Actions workflow (`.github/workflows/ci-cd.yml`) that:

1. **Linting & Formatting**: Runs ruff to check code style
2. **Type Checking**: Runs mypy for static type analysis
3. **Testing**: Executes pytest across multiple Python versions (3.9, 3.10, 3.11, 3.12)
4. **Coverage**: Generates coverage reports and uploads to Codecov
5. **Build**: Validates package can be built
6. **Docker**: Builds and optionally pushes Docker images

### Setting Up CI/CD

1. Enable GitHub Actions in your repository
2. Add secrets for sensitive data:
   - `CODECOV_TOKEN` for coverage reports
   - `DOCKER_USERNAME` and `DOCKER_PASSWORD` for Docker Hub
3. Push to trigger the pipeline

## Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env` with your settings:
- `APP_ENV`: development, staging, or production
- `LOG_LEVEL`: DEBUG, INFO, WARNING, ERROR
- `MLFLOW_TRACKING_URI`: MLflow server URL

### Configuration Files

- `.editorconfig`: Ensures consistent coding styles across editors
- `.pre-commit-config.yaml`: Pre-commit hook configurations
- `pyproject.toml`: All Python tool configurations
- `Makefile`: Common development commands

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Guide

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests and linting: `make test lint`
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Ruff](https://github.com/astral-sh/ruff) for fast Python linting and formatting
- [pytest](https://pytest.org/) for testing framework
- [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) for beautiful documentation
- [MLflow](https://mlflow.org/) for experiment tracking

## Support

- 📖 [Documentation](https://your-docs-url.com)
- 🐛 [Issue Tracker](https://github.com/username/ml-template/issues)
- 💬 [Discussions](https://github.com/username/ml-template/discussions)

## Roadmap

- [ ] Add example ML pipeline
- [ ] Add data validation with Great Expectations
- [ ] Add automated dependency updates with Dependabot
- [ ] Add performance benchmarking suite
- [ ] Add cloud deployment examples (AWS, GCP, Azure)
