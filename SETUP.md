# Setup Guide

This guide will help you set up the ML Template project from scratch.

## Quick Setup

```bash
# Clone the repository
git clone https://github.com/username/ml-template.git
cd ml-template

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -e ".[dev,ml,docs]"

# Install pre-commit hooks
pre-commit install

# Copy environment file
cp .env.example .env

# Run tests to verify setup
pytest
```

## Detailed Setup Steps

### 1. Python Environment

Ensure you have Python 3.9 or higher:

```bash
python --version  # Should be 3.9+
```

### 2. Virtual Environment

Create an isolated Python environment:

```bash
# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate  # Unix/macOS
# OR
.venv\Scripts\activate  # Windows
```

### 3. Install Dependencies

Install the package with all optional dependencies:

```bash
# Production dependencies only
pip install -e .

# Development dependencies
pip install -e ".[dev]"

# ML dependencies
pip install -e ".[ml]"

# Documentation dependencies
pip install -e ".[docs]"

# All dependencies
pip install -e ".[dev,ml,docs]"
```

### 4. Pre-commit Hooks

Set up pre-commit hooks for code quality:

```bash
pre-commit install

# Test the hooks
pre-commit run --all-files
```

### 5. Environment Configuration

Configure your environment:

```bash
# Copy example environment file
cp .env.example .env

# Edit with your settings
nano .env  # or your preferred editor
```

### 6. Verify Installation

Run tests to ensure everything works:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test types
pytest -m unit
pytest -m integration
```

## Docker Setup

### Build Docker Image

```bash
# Production image
docker build -t ml-template:latest -f docker/Dockerfile .

# Development image
docker build -t ml-template:dev -f docker/Dockerfile.dev .
```

### Run with Docker Compose

```bash
# Start all services
docker-compose -f docker/docker-compose.yml up

# Start in detached mode
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f

# Stop services
docker-compose -f docker/docker-compose.yml down
```

### Access Services

- **Application**: http://localhost:8000
- **MLflow**: http://localhost:5000
- **Jupyter**: http://localhost:8888

## IDE Setup

### VS Code

1. Install recommended extensions:
   - Python
   - Pylance
   - Ruff
   - Even Better TOML

2. Configure settings (`.vscode/settings.json`):

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.codeActionsOnSave": {
      "source.organizeImports": true
    }
  }
}
```

### PyCharm

1. Set Python interpreter:
   - File → Settings → Project → Python Interpreter
   - Add → Existing Environment
   - Select `.venv/bin/python`

2. Enable Ruff:
   - Settings → Tools → Ruff
   - Enable Ruff

3. Configure code style:
   - Settings → Editor → Code Style → Python
   - Set line length to 100

## Common Issues

### Issue: `pip` not found

**Solution**: Use `python -m pip` instead:
```bash
python -m pip install --upgrade pip
```

### Issue: Permission denied

**Solution**: Don't use `sudo`, use a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Issue: Import errors

**Solution**: Install package in editable mode:
```bash
pip install -e .
```

### Issue: Pre-commit hooks fail

**Solution**: Run hooks manually and fix issues:
```bash
pre-commit run --all-files
ruff check --fix .
ruff format .
```

## Development Workflow

### Daily Workflow

```bash
# Activate environment
source .venv/bin/activate

# Pull latest changes
git pull origin main

# Create feature branch
git checkout -b feature/my-feature

# Make changes and test
# ... edit code ...
pytest

# Format and lint
ruff format .
ruff check .

# Commit (pre-commit hooks run automatically)
git add .
git commit -m "Add feature"

# Push and create PR
git push origin feature/my-feature
```

### Using Make Commands

```bash
# See available commands
make help

# Run tests
make test

# Format code
make format

# Run linting
make lint

# Type checking
make type-check

# Clean build artifacts
make clean

# Start documentation server
make docs
```

## Next Steps

- Read the [User Guide](docs/user-guide/getting-started.md)
- Follow [Tutorials](docs/tutorials/basic-example.md)
- Review [API Documentation](docs/api/config.md)
- Check [Contributing Guidelines](CONTRIBUTING.md)

## Getting Help

- Check the [Documentation](docs/)
- Read the [FAQ](docs/faq.md)
- Open an [Issue](https://github.com/username/ml-template/issues)
- Join [Discussions](https://github.com/username/ml-template/discussions)
