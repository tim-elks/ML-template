# ML Workflow Tutorial

This tutorial demonstrates a complete machine learning workflow using the ML Template, including experiment tracking with MLflow.

## Overview

You'll learn:

1. Data loading and preprocessing
2. Model training with hyperparameter tuning
3. Experiment tracking with MLflow
4. Model evaluation
5. Model persistence

## Setup

Ensure you have ML dependencies installed:

```bash
pip install -e ".[ml]"
```

## Complete Workflow

### 1. Project Structure

Organize your ML project:

```
ml-template/
├── data/
│   ├── raw/              # Original data
│   ├── processed/        # Cleaned data
│   └── external/         # Reference data
├── models/               # Trained models
├── notebooks/            # Jupyter notebooks
│   └── exploratory/      # EDA notebooks
└── src/ml_template/
    └── core/
        └── models.py     # Model implementations
```

### 2. Data Preparation

Create a data preparation script:

```python
"""Data preparation module."""

import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from ml_template.config import load_config
from ml_template.utils.helpers import save_json

def prepare_data():
    """Prepare and split data for training."""
    config = load_config()

    # Load raw data (example with synthetic data)
    from sklearn.datasets import make_classification
    X, y = make_classification(
        n_samples=5000,
        n_features=50,
        n_informative=30,
        n_redundant=10,
        random_state=42
    )

    # Split data
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.5, random_state=42
    )

    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    X_test_scaled = scaler.transform(X_test)

    # Save processed data
    processed_path = config.data.processed_data_path
    np.save(processed_path / "X_train.npy", X_train_scaled)
    np.save(processed_path / "X_val.npy", X_val_scaled)
    np.save(processed_path / "X_test.npy", X_test_scaled)
    np.save(processed_path / "y_train.npy", y_train)
    np.save(processed_path / "y_val.npy", y_val)
    np.save(processed_path / "y_test.npy", y_test)

    # Save metadata
    metadata = {
        "n_train": len(X_train),
        "n_val": len(X_val),
        "n_test": len(X_test),
        "n_features": X_train.shape[1],
    }
    save_json(metadata, processed_path / "metadata.json")

    return X_train_scaled, X_val_scaled, X_test_scaled, y_train, y_val, y_test

if __name__ == "__main__":
    prepare_data()
    print("Data preparation complete!")
```

### 3. Model Training with MLflow

Create a training script with experiment tracking:

```python
"""Model training with MLflow tracking."""

import numpy as np
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from ml_template.config import load_config
from ml_template.utils.helpers import load_json

def train_model(params=None):
    """Train model with MLflow tracking."""
    config = load_config()

    # Set MLflow tracking URI
    if config.mlflow.enabled:
        mlflow.set_tracking_uri(config.mlflow.tracking_uri)
        mlflow.set_experiment(config.mlflow.experiment_name)

    # Load data
    processed_path = config.data.processed_data_path
    X_train = np.load(processed_path / "X_train.npy")
    X_val = np.load(processed_path / "X_val.npy")
    y_train = np.load(processed_path / "y_train.npy")
    y_val = np.load(processed_path / "y_val.npy")

    # Default parameters
    if params is None:
        params = {
            "n_estimators": 100,
            "max_depth": 10,
            "min_samples_split": 5,
            "random_state": 42
        }

    # Start MLflow run
    with mlflow.start_run():
        # Log parameters
        mlflow.log_params(params)

        # Train model
        model = RandomForestClassifier(**params)
        model.fit(X_train, y_train)

        # Evaluate
        y_pred_train = model.predict(X_train)
        y_pred_val = model.predict(X_val)

        # Calculate metrics
        metrics = {
            "train_accuracy": accuracy_score(y_train, y_pred_train),
            "train_f1": f1_score(y_train, y_pred_train),
            "val_accuracy": accuracy_score(y_val, y_pred_val),
            "val_precision": precision_score(y_val, y_pred_val),
            "val_recall": recall_score(y_val, y_pred_val),
            "val_f1": f1_score(y_val, y_pred_val),
        }

        # Log metrics
        mlflow.log_metrics(metrics)

        # Log model
        mlflow.sklearn.log_model(model, "model")

        # Save model locally
        import joblib
        model_path = config.model_path / "random_forest.joblib"
        joblib.dump(model, model_path)
        mlflow.log_artifact(str(model_path))

        print(f"Training complete!")
        print(f"Validation Accuracy: {metrics['val_accuracy']:.4f}")
        print(f"Validation F1: {metrics['val_f1']:.4f}")

        return model, metrics

if __name__ == "__main__":
    train_model()
```

### 4. Hyperparameter Tuning

Perform hyperparameter search:

```python
"""Hyperparameter tuning with MLflow."""

import mlflow
from itertools import product

from train import train_model

def tune_hyperparameters():
    """Grid search over hyperparameters."""
    # Define parameter grid
    param_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth": [5, 10, 15, None],
        "min_samples_split": [2, 5, 10],
    }

    # Generate all combinations
    keys = param_grid.keys()
    values = param_grid.values()
    param_combinations = [dict(zip(keys, v)) for v in product(*values)]

    best_model = None
    best_score = 0
    best_params = None

    for params in param_combinations:
        params["random_state"] = 42
        print(f"\nTraining with params: {params}")

        model, metrics = train_model(params)

        if metrics["val_f1"] > best_score:
            best_score = metrics["val_f1"]
            best_model = model
            best_params = params

    print(f"\nBest parameters: {best_params}")
    print(f"Best validation F1: {best_score:.4f}")

    return best_model, best_params

if __name__ == "__main__":
    tune_hyperparameters()
```

### 5. Model Evaluation

Comprehensive model evaluation:

```python
"""Model evaluation script."""

import numpy as np
import joblib
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)

from ml_template.config import load_config
from ml_template.utils.helpers import save_json

def evaluate_model(model_path=None):
    """Evaluate trained model on test set."""
    config = load_config()

    # Load model
    if model_path is None:
        model_path = config.model_path / "random_forest.joblib"
    model = joblib.load(model_path)

    # Load test data
    processed_path = config.data.processed_data_path
    X_test = np.load(processed_path / "X_test.npy")
    y_test = np.load(processed_path / "y_test.npy")

    # Predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)

    # Metrics
    metrics = {
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision": float(precision_score(y_test, y_pred)),
        "recall": float(recall_score(y_test, y_pred)),
        "f1": float(f1_score(y_test, y_pred)),
    }

    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)

    # Classification report
    report = classification_report(y_test, y_pred)

    # Print results
    print("Test Set Evaluation:")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall: {metrics['recall']:.4f}")
    print(f"F1 Score: {metrics['f1']:.4f}")
    print("\nConfusion Matrix:")
    print(cm)
    print("\nClassification Report:")
    print(report)

    # Save results
    save_json(metrics, config.model_path / "test_metrics.json")

    return metrics

if __name__ == "__main__":
    evaluate_model()
```

### 6. Running the Workflow

Execute the complete workflow:

```bash
# 1. Prepare data
python scripts/prepare_data.py

# 2. Train model
python scripts/train.py

# 3. Tune hyperparameters (optional)
python scripts/tune.py

# 4. Evaluate model
python scripts/evaluate.py
```

### 7. Using MLflow UI

Start MLflow server to view experiments:

```bash
# Start MLflow server
mlflow ui --port 5000

# Or with Docker Compose
docker-compose up mlflow
```

Access at: http://localhost:5000

## Best Practices

1. **Version control**: Track data and model versions
2. **Experiment tracking**: Use MLflow for all experiments
3. **Reproducibility**: Set random seeds consistently
4. **Validation**: Use validation set for hyperparameter tuning
5. **Testing**: Keep test set for final evaluation only
6. **Documentation**: Document model choices and results

## Next Steps

- Explore [Docker Setup](docker.md)
- Learn about [Configuration](../user-guide/configuration.md)
- Check the [API Reference](../api/models.md)
