# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-28

### Added

#### Project Structure
- Complete Python package structure with `src/ml_template/`
- Organized test structure with unit, integration, and performance tests
- Data directories for raw, processed, and external data
- Models directory for saved model artifacts
- Notebooks directory for exploratory work and examples
- Scripts directory for utility scripts

#### Configuration & Settings
- Pydantic-based configuration management with type validation
- Environment variable loading from `.env` files
- Comprehensive `pyproject.toml` with all tool configurations
- `.editorconfig` for consistent coding styles
- `.env.example` template for environment configuration
- Separate dependency groups: dev, ml, docs

#### Code Quality Tools
- **Ruff** for fast linting and formatting (replaces Black, isort, flake8)
- **MyPy** for static type checking with strict configuration
- **Pre-commit hooks** with automatic code quality checks
- **Pytest** with coverage reporting and test markers
- Line length set to 100 characters across all tools

#### Testing Framework
- Pytest configuration with markers (unit, integration, slow)
- Test fixtures in `conftest.py`
- Comprehensive unit tests for config, models, and utilities
- Coverage reporting (term, HTML, XML)
- Example integration and performance test structure

#### Documentation
- **MkDocs Material** theme for beautiful documentation
- Auto-generated API documentation with mkdocstrings
- User guide with getting started, configuration, and CLI usage
- Tutorials for basic usage, ML workflow, and Docker setup
- Contributing guidelines with code of conduct
- Comprehensive README with badges and quick start
- Setup guide with troubleshooting
- Implementation summary document

#### Core Features
- Base model classes with fit/predict interface
- Configuration management with nested configs (data, model, MLflow)
- Utility functions (timer, retry, JSON operations)
- Logging setup with Loguru (console and file)
- CLI entry point with `__main__.py`
- Profiling utilities with decorators

#### CI/CD Pipeline
- GitHub Actions workflow for continuous integration
- Linting and formatting checks with Ruff
- Type checking with MyPy across all Python versions
- Testing on Python 3.9, 3.10, 3.11, 3.12
- Coverage reporting with Codecov integration
- Package build validation
- Docker image building and pushing

#### Docker Support
- Multi-stage production Dockerfile for optimized images
- Development Dockerfile with hot-reload support
- Docker Compose with three services:
  - **app**: Main application
  - **mlflow**: Experiment tracking server
  - **jupyter**: Interactive development environment
- Volume mounts for development workflow
- Health checks and non-root user configuration
- Network isolation and service orchestration

#### ML-Specific Features
- MLflow configuration for experiment tracking
- Structured data directories (raw, processed, external)
- Model persistence patterns (save/load)
- Example model classes with sklearn-like interface
- Jupyter notebook organization
- ML dependencies group in pyproject.toml

#### Development Tools
- Makefile with common development commands
- Pre-commit hooks (Ruff, MyPy, file checks)
- Profiling decorators and scripts
- Git ignore patterns for Python/ML projects
- EditorConfig for IDE consistency

#### Documentation Files
- README.md with project overview
- CONTRIBUTING.md with contribution guidelines
- SETUP.md with detailed setup instructions
- LICENSE (MIT)
- CHANGELOG.md (this file)
- IMPLEMENTATION_SUMMARY.md with feature overview

### Technical Decisions

#### Why Ruff over Black?
- 10-100x faster than traditional tools
- Combines linting + formatting in one tool
- Compatible with Black's formatting style
- Includes import sorting (replaces isort)
- Single configuration, less overhead

#### Why include Profiling?
- Essential for optimizing ML pipelines
- Identifies performance bottlenecks
- Provides timing decorators for easy use
- Outputs can be analyzed with pstats
- Critical for production ML systems

#### Why Docker Compose?
- Orchestrates multiple services (app, MLflow, Jupyter)
- Consistent development environment
- Easy service scaling and management
- Network isolation and security
- Volume persistence across restarts

#### Why MyPy?
- Catches type errors before runtime
- Improves code documentation
- Enables better IDE autocomplete
- Makes refactoring safer
- Essential for team collaboration

#### Configuration Files Rationale
- **.gitignore**: Prevents committing build artifacts, secrets, large files
- **.editorconfig**: Ensures consistent formatting across editors/IDEs
- **.env.example**: Documents required environment variables safely
- **Makefile**: Simplifies complex commands, documents workflows
- **pyproject.toml**: Single source of truth for all tool configurations

### Dependencies

#### Core
- pydantic >= 2.0.0 (configuration management)
- loguru >= 0.7.0 (logging)
- python-dotenv >= 1.0.0 (environment variables)

#### Development
- pytest >= 7.4.0 (testing framework)
- pytest-cov >= 4.1.0 (coverage reporting)
- ruff >= 0.1.0 (linting and formatting)
- mypy >= 1.7.0 (type checking)
- pre-commit >= 3.5.0 (git hooks)

#### ML (Optional)
- numpy >= 1.24.0
- pandas >= 2.0.0
- scikit-learn >= 1.3.0
- mlflow >= 2.9.0
- jupyter >= 1.0.0

#### Documentation (Optional)
- mkdocs >= 1.5.0
- mkdocs-material >= 9.4.0
- mkdocstrings[python] >= 0.24.0

### Notes
- Python 3.9+ required
- All tools configured in pyproject.toml
- Pre-commit hooks enforce code quality
- Docker optional but recommended
- Comprehensive documentation included
