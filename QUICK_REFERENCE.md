# ML Template - Quick Reference

## 🚀 Quick Start

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,ml,docs]"
pre-commit install

# Run
python -m ml_template
```

## 📋 Essential Commands

### Testing
```bash
pytest                    # All tests
pytest -m unit           # Unit tests only
pytest --cov=src         # With coverage
make test                # Via Makefile
```

### Code Quality
```bash
ruff format .            # Format code
ruff check .             # Lint code
ruff check --fix .       # Auto-fix issues
mypy src                 # Type checking
make format lint         # Run all checks
```

### Git Workflow
```bash
git checkout -b feature/name
# Make changes
pytest && make format lint
git commit -m "message"  # Hooks run automatically
git push origin feature/name
```

### Docker
```bash
docker-compose up        # Start all services
docker-compose up -d     # Detached mode
docker-compose logs -f   # View logs
docker-compose down      # Stop services
```

### Documentation
```bash
cd docs && mkdocs serve  # Local preview
mkdocs build             # Build static site
mkdocs gh-deploy         # Deploy to GitHub Pages
```

## 🗂️ Project Structure

```
ml-template/
├── src/ml_template/     # Main package
│   ├── config.py        # Configuration
│   ├── __main__.py      # CLI entry
│   ├── core/            # Business logic
│   └── utils/           # Utilities
├── tests/               # Test suite
│   ├── unit/            # Unit tests
│   ├── integration/     # Integration tests
│   └── fixtures/        # Test data
├── docs/                # Documentation
├── docker/              # Docker configs
├── scripts/             # Utility scripts
├── data/                # Data storage
├── models/              # Saved models
└── notebooks/           # Jupyter notebooks
```

## ⚙️ Configuration

### Environment Variables
```bash
APP_ENV=development      # Environment
LOG_LEVEL=INFO          # Logging level
DEBUG=false             # Debug mode
MLFLOW_TRACKING_URI=... # MLflow server
```

### Load Config
```python
from ml_template.config import load_config
config = load_config()
```

## 🧪 Writing Tests

```python
import pytest
from ml_template.core.models import ExampleModel

@pytest.mark.unit
def test_model_creation():
    model = ExampleModel(name="test")
    assert model.name == "test"
```

## 🐳 Docker Services

- **App**: http://localhost:8000
- **MLflow**: http://localhost:5000
- **Jupyter**: http://localhost:8888

## 📝 Code Examples

### Basic Usage
```python
from ml_template.config import load_config
from ml_template.core.models import ExampleModel
import numpy as np

config = load_config()
model = ExampleModel()
X = np.random.rand(100, 10)
y = np.random.randint(0, 2, 100)
model.fit(X, y)
predictions = model.predict(X)
```

### With Utilities
```python
from ml_template.utils.helpers import timer, save_json

@timer
def train_model():
    # Training code
    pass

results = {"accuracy": 0.95}
save_json(results, "results.json")
```

### Profiling
```python
from scripts.profile import profile

@profile
def expensive_function():
    # Code to profile
    pass
```

## 🎯 Common Tasks

### Add New Model
1. Create class in `src/ml_template/core/models.py`
2. Inherit from `BaseModel`
3. Implement `fit()` and `predict()`
4. Add tests in `tests/unit/test_models.py`

### Add New Utility
1. Add function to `src/ml_template/utils/helpers.py`
2. Export in `src/ml_template/utils/__init__.py`
3. Add tests in `tests/unit/test_utils.py`
4. Document with docstring

### Update Configuration
1. Edit `src/ml_template/config.py`
2. Update `.env.example`
3. Document in `docs/user-guide/configuration.md`

## 🔧 Makefile Commands

```bash
make help            # Show all commands
make install         # Install package
make dev-install     # Install with dev deps
make test            # Run tests
make lint            # Check code
make format          # Format code
make type-check      # Run mypy
make clean           # Remove artifacts
make docs            # Serve documentation
make docker-build    # Build Docker image
make docker-run      # Run with compose
```

## 📚 Documentation Links

- **Setup**: [SETUP.md](SETUP.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)
- **API Reference**: [docs/api/](docs/api/)
- **Tutorials**: [docs/tutorials/](docs/tutorials/)
- **Implementation Summary**: [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)

## 🐛 Troubleshooting

### Import Errors
```bash
pip install -e .
```

### Permission Errors
```bash
# Don't use sudo, use venv
python3 -m venv .venv
source .venv/bin/activate
```

### Docker Port Conflicts
```yaml
# Change in docker-compose.yml
ports:
  - "8001:8000"  # Use different host port
```

### Pre-commit Failures
```bash
pre-commit run --all-files
ruff check --fix .
```

## 💡 Tips

1. **Use Ruff**: Handles both linting and formatting
2. **Type Hints**: Add them to all functions
3. **Test Markers**: Use `@pytest.mark.unit` etc.
4. **Environment Files**: Different `.env` per environment
5. **Pre-commit**: Let it catch issues before push
6. **Documentation**: Update docs with code changes
7. **MLflow**: Track all experiments
8. **Docker**: Use compose for consistent environments

## 📞 Getting Help

- Check [SETUP.md](SETUP.md) for detailed setup
- Read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines
- View [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) for features
- Browse [docs/](docs/) for comprehensive documentation

## ✨ Next Steps

1. Customize `pyproject.toml` with your project details
2. Update `README.md` with your project description
3. Configure `.env` with your settings
4. Add your models and logic
5. Write tests
6. Update documentation
7. Setup CI/CD with your repository
8. Deploy!

---

**Happy Coding! 🎉**
