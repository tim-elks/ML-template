# Contributing Guidelines

Thank you for considering contributing to this project! We welcome contributions from everyone.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Code Standards](#code-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Enhancements](#suggesting-enhancements)

## Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behavior includes:**
- Harassment, trolling, or discriminatory comments
- Publishing others' private information without permission
- Other conduct which could reasonably be considered inappropriate

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/ml-template.git
   cd ml-template
   ```
3. **Add upstream remote**:
   ```bash
   git remote add upstream https://github.com/original-owner/ml-template.git
   ```
4. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Setup

### Install Dependencies

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install development dependencies
pip install -e ".[dev,ml,docs]"

# Install pre-commit hooks
pre-commit install
```

### Verify Setup

```bash
# Run tests
pytest

# Run linting
ruff check .

# Run type checking
mypy src
```

## How to Contribute

### Types of Contributions

We welcome many types of contributions:

- **Bug fixes**: Fix existing issues
- **New features**: Add new functionality
- **Documentation**: Improve or add documentation
- **Tests**: Add or improve test coverage
- **Performance**: Optimize existing code
- **Refactoring**: Improve code structure

### Contribution Workflow

1. **Find or create an issue** describing what you'll work on
2. **Discuss your approach** in the issue comments (for large changes)
3. **Write your code** following our standards
4. **Add tests** for new functionality
5. **Update documentation** as needed
6. **Submit a pull request**

## Code Standards

### Style Guide

We use Ruff for both linting and formatting (no need for Black separately):

- **Line length**: 100 characters maximum
- **Import sorting**: Automatically handled by Ruff
- **Docstrings**: Google style docstrings
- **Type hints**: Required for all public functions

### Example Code

```python
from typing import Optional

def process_data(
    data: list[dict[str, any]],
    filter_key: Optional[str] = None,
) -> list[dict[str, any]]:
    """Process and optionally filter data.

    Args:
        data: List of dictionaries containing data to process.
        filter_key: Optional key to filter data by.

    Returns:
        Processed and filtered data.

    Raises:
        ValueError: If data is empty.

    Examples:
        >>> data = [{"name": "Alice", "age": 30}]
        >>> process_data(data)
        [{"name": "Alice", "age": 30}]
    """
    if not data:
        raise ValueError("Data cannot be empty")

    # Processing logic here
    return data
```

### Type Hints

All public functions must have type hints:

```python
# Good ✓
def calculate_score(value: float, weight: float = 1.0) -> float:
    return value * weight

# Bad ✗
def calculate_score(value, weight=1.0):
    return value * weight
```

### Docstrings

Use Google-style docstrings:

```python
def train_model(X: np.ndarray, y: np.ndarray, epochs: int = 10) -> Model:
    """Train a machine learning model.

    This function trains a model using the provided data and configuration.

    Args:
        X: Training features of shape (n_samples, n_features).
        y: Training labels of shape (n_samples,).
        epochs: Number of training epochs. Defaults to 10.

    Returns:
        Trained model instance.

    Raises:
        ValueError: If X and y have incompatible shapes.

    Example:
        >>> X = np.array([[1, 2], [3, 4]])
        >>> y = np.array([0, 1])
        >>> model = train_model(X, y, epochs=5)
    """
    pass
```

## Testing

### Writing Tests

- Place unit tests in `tests/unit/`
- Place integration tests in `tests/integration/`
- Use descriptive test names: `test_<function>_<scenario>_<expected_behavior>`

```python
import pytest
from ml_template.core.models import ExampleModel

class TestExampleModel:
    """Tests for ExampleModel class."""

    def test_init_creates_instance(self):
        """Test that initialization creates a valid instance."""
        model = ExampleModel()
        assert model is not None

    def test_predict_with_valid_input_returns_result(self):
        """Test that predict returns result with valid input."""
        model = ExampleModel()
        result = model.predict([1, 2, 3])
        assert result is not None

    def test_predict_with_invalid_input_raises_error(self):
        """Test that predict raises error with invalid input."""
        model = ExampleModel()
        with pytest.raises(ValueError):
            model.predict([])
```

### Test Markers

Use markers to categorize tests:

```python
import pytest

@pytest.mark.unit
def test_basic_function():
    """Fast unit test."""
    pass

@pytest.mark.integration
def test_full_pipeline():
    """Integration test requiring external resources."""
    pass

@pytest.mark.slow
def test_performance_benchmark():
    """Slow test for performance benchmarking."""
    pass
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test types
pytest -m unit
pytest -m integration
pytest -m "not slow"

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/unit/test_models.py

# Run specific test
pytest tests/unit/test_models.py::TestExampleModel::test_init
```

### Coverage Requirements

- Maintain **minimum 80%** test coverage
- New code should have **90%+** coverage
- Critical paths require **100%** coverage

## Pull Request Process

### Before Submitting

1. **Sync with upstream**:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Run all checks**:
   ```bash
   # Format code
   ruff format .

   # Run linting
   ruff check .

   # Run type checking
   mypy src

   # Run tests
   pytest
   ```

3. **Update documentation** if needed
4. **Add entry to CHANGELOG** (if applicable)

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the tests you ran

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests pass
- [ ] No new warnings
```

### Review Process

1. **Automated checks** must pass (CI/CD pipeline)
2. **At least one reviewer** must approve
3. **All conversations** must be resolved
4. **Maintainer merges** the PR

### After Merge

1. **Delete your branch**:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. **Update your fork**:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Reporting Bugs

### Before Submitting a Bug Report

- Check the documentation
- Search existing issues to avoid duplicates
- Collect relevant information:
  - Python version
  - Operating system
  - Package versions
  - Steps to reproduce

### Bug Report Template

```markdown
**Describe the bug**
Clear and concise description

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen

**Screenshots**
If applicable, add screenshots

**Environment**
- OS: [e.g., macOS 13.0]
- Python version: [e.g., 3.11.0]
- Package version: [e.g., 0.1.0]

**Additional context**
Any other relevant information
```

## Suggesting Enhancements

### Enhancement Proposal Template

```markdown
**Is your feature request related to a problem?**
Clear description of the problem

**Describe the solution you'd like**
Clear description of desired functionality

**Describe alternatives considered**
Other solutions you've considered

**Additional context**
Any other context, mockups, or examples
```

## Development Tips

### Useful Commands

```bash
# Install package in editable mode
pip install -e ".[dev]"

# Run tests with verbose output
pytest -v

# Run tests with print statements
pytest -s

# Drop into debugger on failure
pytest --pdb

# Profile code
python -m cProfile -o output.prof script.py

# Format imports
ruff check --select I --fix .

# Check specific files
ruff check src/ml_template/core/
```

### IDE Setup

#### VS Code

Install recommended extensions:
- Python
- Pylance
- Ruff
- Even Better TOML

Settings (`.vscode/settings.json`):
```json
{
  "python.linting.enabled": true,
  "python.linting.ruffEnabled": true,
  "editor.formatOnSave": true,
  "python.formatting.provider": "none",
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.codeActionsOnSave": {
      "source.organizeImports": true
    }
  }
}
```

#### PyCharm

1. Enable Ruff in Settings → Tools → Ruff
2. Set line length to 100 in Code Style → Python
3. Enable type checking with mypy

## Questions?

If you have questions:
- Open a discussion on GitHub
- Ask in pull request comments
- Check existing documentation

Thank you for contributing! 🎉
