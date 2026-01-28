# Command Line Interface

The ML Template provides a simple CLI for running the application.

## Basic Usage

### Running the Application

```bash
# Run with default configuration
python -m ml_template

# Or if installed
ml-template
```

### Help

```bash
python -m ml_template --help
```

## Configuration via CLI

### Environment Variables

Set configuration through environment variables:

```bash
# Set environment
export APP_ENV=production
export LOG_LEVEL=WARNING
python -m ml_template

# Or inline
APP_ENV=production LOG_LEVEL=WARNING python -m ml_template
```

### Custom Config File

```bash
# Use custom .env file
python -m ml_template --env-file .env.production
```

## Common Commands

### Development

```bash
# Run with debug logging
LOG_LEVEL=DEBUG python -m ml_template

# Run with profiling enabled
ENABLE_PROFILING=true python -m ml_template
```

### Testing

```bash
# Run tests
pytest

# Run specific test file
pytest tests/unit/test_config.py

# Run with coverage
pytest --cov=src --cov-report=html

# Run with markers
pytest -m unit           # Unit tests only
pytest -m integration    # Integration tests only
pytest -m "not slow"     # Skip slow tests
```

### Code Quality

```bash
# Lint code
ruff check .

# Auto-fix issues
ruff check --fix .

# Format code
ruff format .

# Type checking
mypy src

# Run all checks
make lint format type-check
```

### Documentation

```bash
# Serve documentation locally
cd docs && mkdocs serve

# Build documentation
mkdocs build

# Deploy to GitHub Pages
mkdocs gh-deploy
```

### Profiling

```bash
# Profile a script
python scripts/profile.py

# Or use the profiler decorator in code
python -m ml_template.utils.profiler
```

## Makefile Commands

The project includes a Makefile for common tasks:

```bash
# Show available commands
make help

# Install package
make install          # Production dependencies
make dev-install      # All dependencies

# Testing
make test            # Run all tests
make test-unit       # Unit tests only
make test-integration # Integration tests only

# Code quality
make lint            # Run linter
make format          # Format code
make type-check      # Type checking
make pre-commit      # Run pre-commit hooks

# Cleanup
make clean           # Remove build artifacts

# Documentation
make docs            # Serve documentation

# Docker
make docker-build    # Build Docker image
make docker-run      # Run with Docker Compose

# Profiling
make profile         # Run profiler
```

## Environment Variables Reference

### Application Settings

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | `ml-template` | Application name |
| `APP_ENV` | `development` | Environment (development/staging/production) |
| `LOG_LEVEL` | `INFO` | Logging level (DEBUG/INFO/WARNING/ERROR/CRITICAL) |
| `DEBUG` | `false` | Enable debug mode |

### Paths

| Variable | Default | Description |
|----------|---------|-------------|
| `MODEL_PATH` | `models/` | Directory for saved models |
| `DATA_PATH` | `data/` | Root data directory |

### MLflow

| Variable | Default | Description |
|----------|---------|-------------|
| `MLFLOW_TRACKING_URI` | `http://localhost:5000` | MLflow tracking server URI |
| `MLFLOW_EXPERIMENT_NAME` | `default` | MLflow experiment name |

### Feature Flags

| Variable | Default | Description |
|----------|---------|-------------|
| `ENABLE_PROFILING` | `false` | Enable performance profiling |
| `ENABLE_CACHING` | `true` | Enable caching |

## Examples

### Development Workflow

```bash
# 1. Activate environment
source .venv/bin/activate

# 2. Run application in debug mode
LOG_LEVEL=DEBUG python -m ml_template

# 3. Run tests
pytest -v

# 4. Format and lint
make format lint

# 5. Commit changes
git add .
git commit -m "Add feature"  # Pre-commit hooks run automatically
```

### Production Deployment

```bash
# 1. Set production environment
export APP_ENV=production
export LOG_LEVEL=WARNING

# 2. Run application
python -m ml_template

# 3. Or with Docker
docker run -e APP_ENV=production ml-template:latest
```

### Running Scripts

```bash
# Data preparation
python scripts/prepare_data.py

# Model training
python scripts/train.py

# Model evaluation
python scripts/evaluate.py

# Profiling
python scripts/profile.py
```

### Jupyter Notebooks

```bash
# Start Jupyter Lab
jupyter lab

# Or with Docker Compose
docker-compose up jupyter
# Access at http://localhost:8888
```

## Tips

1. **Use Make**: Simplifies common tasks
2. **Environment files**: Use different `.env` files for different environments
3. **Logging**: Adjust `LOG_LEVEL` based on environment
4. **Testing**: Run tests before committing
5. **Pre-commit**: Let hooks catch issues early

## Troubleshooting

### Command not found

**Issue**: `ml-template: command not found`

**Solution**: Install package or use `python -m ml_template`
```bash
pip install -e .
```

### Module import errors

**Issue**: `ModuleNotFoundError: No module named 'ml_template'`

**Solution**: Install package in editable mode
```bash
pip install -e .
```

### Permission errors

**Issue**: Permission denied when running commands

**Solution**: Don't use `sudo`, use virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

## Next Steps

- Learn about [Configuration](configuration.md)
- Follow the [Basic Example](../tutorials/basic-example.md)
- Explore [Docker Setup](../tutorials/docker.md)
