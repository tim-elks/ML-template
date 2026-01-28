# Basic Example Tutorial

This tutorial will walk you through using the ML Template for a simple machine learning project.

## Overview

In this tutorial, you'll learn how to:

1. Set up the project
2. Load and configure settings
3. Create and train a model
4. Make predictions
5. Save and load models

## Prerequisites

- Python 3.9+
- ML Template installed with dev dependencies

## Step 1: Project Setup

First, ensure you have the project set up:

```bash
# Activate virtual environment
source .venv/bin/activate

# Verify installation
python -c "import ml_template; print(ml_template.__version__)"
```

## Step 2: Configuration

Create a configuration for your project:

```python
from ml_template.config import load_config, setup_directories

# Load configuration
config = load_config()

# Set up project directories
setup_directories(config)

print(f"App: {config.app_name}")
print(f"Environment: {config.app_env}")
print(f"Model path: {config.model_path}")
```

## Step 3: Prepare Data

Let's create some sample data:

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

# Generate synthetic dataset
X, y = make_classification(
    n_samples=1000,
    n_features=20,
    n_informative=15,
    n_redundant=5,
    random_state=42
)

# Split into train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"Training samples: {len(X_train)}")
print(f"Test samples: {len(X_test)}")
```

## Step 4: Create and Train Model

Use the template's model classes:

```python
from ml_template.core.models import ExampleModel

# Create model with parameters
model = ExampleModel(
    name="my_classifier",
    param1=10,
    param2="value"
)

# Train the model
model.fit(X_train, y_train)

print(f"Model trained: {model.is_fitted}")
```

## Step 5: Make Predictions

Generate predictions on test data:

```python
# Make predictions
predictions = model.predict(X_test)

# Calculate accuracy (if you have sklearn installed)
from sklearn.metrics import accuracy_score

# For this example, we'll create dummy predictions
# In a real scenario, your model would make actual predictions
accuracy = accuracy_score(y_test, np.random.randint(0, 2, len(y_test)))
print(f"Accuracy: {accuracy:.2f}")
```

## Step 6: Using Utilities

Leverage helper functions:

```python
from ml_template.utils.helpers import timer, save_json, load_json

# Time a function
@timer
def expensive_operation():
    return sum(i**2 for i in range(1000000))

result = expensive_operation()

# Save results
results_dict = {
    "accuracy": float(accuracy),
    "samples": len(X_test),
    "model": model.name
}

save_json(results_dict, config.model_path / "results.json")

# Load results
loaded_results = load_json(config.model_path / "results.json")
print(f"Loaded results: {loaded_results}")
```

## Step 7: Complete Script

Here's the complete script:

```python
"""Basic example using ML Template."""

import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

from ml_template.config import load_config, setup_directories
from ml_template.core.models import ExampleModel
from ml_template.utils.helpers import save_json, timer

def main():
    """Main function."""
    # Setup
    config = load_config()
    setup_directories(config)

    # Generate data
    X, y = make_classification(
        n_samples=1000,
        n_features=20,
        n_informative=15,
        random_state=42
    )
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train model
    @timer
    def train_model():
        model = ExampleModel(name="classifier")
        model.fit(X_train, y_train)
        return model

    model = train_model()

    # Predict
    predictions = model.predict(X_test)

    # Save results
    results = {
        "model": model.name,
        "train_samples": len(X_train),
        "test_samples": len(X_test),
        "predictions_shape": predictions.shape
    }
    save_json(results, config.model_path / "results.json")

    print("Training complete!")
    print(f"Results saved to: {config.model_path / 'results.json'}")

if __name__ == "__main__":
    main()
```

Save this as `examples/basic_example.py` and run:

```bash
python examples/basic_example.py
```

## Next Steps

- Learn about [ML Workflow](ml-workflow.md)
- Explore [Configuration](../user-guide/configuration.md) options
- Read about [Docker Setup](docker.md)
- Check the [API Reference](../api/config.md)

## Tips

1. **Use logging**: The template uses loguru for beautiful logs
2. **Type hints**: Add type hints for better IDE support
3. **Configuration**: Use environment variables for different environments
4. **Testing**: Write tests for your models in `tests/unit/`
5. **Documentation**: Document your code with docstrings
