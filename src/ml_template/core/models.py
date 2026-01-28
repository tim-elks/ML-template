"""Core model classes for ML template."""

from typing import Any, Optional

import numpy as np
from loguru import logger


class BaseModel:
    """Base model class with common functionality."""

    def __init__(self, name: str = "base_model") -> None:
        """Initialize the base model.

        Args:
            name: Model name for identification.
        """
        self.name = name
        self.is_fitted = False
        logger.info(f"Initialized {self.__class__.__name__}: {name}")

    def fit(self, X: np.ndarray, y: Optional[np.ndarray] = None) -> "BaseModel":
        """Fit the model to training data.

        Args:
            X: Training features of shape (n_samples, n_features).
            y: Training labels of shape (n_samples,).

        Returns:
            Self for method chaining.

        Raises:
            ValueError: If input data is invalid.
        """
        if len(X) == 0:
            raise ValueError("Training data cannot be empty")

        logger.info(f"Fitting {self.name} with {len(X)} samples")
        # Add your training logic here
        self.is_fitted = True
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions on new data.

        Args:
            X: Features of shape (n_samples, n_features).

        Returns:
            Predictions of shape (n_samples,).

        Raises:
            RuntimeError: If model has not been fitted.
            ValueError: If input data is invalid.
        """
        if not self.is_fitted:
            raise RuntimeError("Model must be fitted before prediction")

        if len(X) == 0:
            raise ValueError("Input data cannot be empty")

        logger.info(f"Predicting with {self.name} on {len(X)} samples")
        # Add your prediction logic here
        return np.zeros(len(X))

    def save(self, path: str) -> None:
        """Save model to disk.

        Args:
            path: Path to save the model.
        """
        logger.info(f"Saving {self.name} to {path}")
        # Add model saving logic (e.g., joblib, pickle)

    @classmethod
    def load(cls, path: str) -> "BaseModel":
        """Load model from disk.

        Args:
            path: Path to load the model from.

        Returns:
            Loaded model instance.
        """
        logger.info(f"Loading model from {path}")
        # Add model loading logic
        return cls()


class ExampleModel(BaseModel):
    """Example model implementation."""

    def __init__(self, name: str = "example_model", **kwargs: Any) -> None:
        """Initialize the example model.

        Args:
            name: Model name.
            **kwargs: Additional model parameters.
        """
        super().__init__(name=name)
        self.parameters = kwargs
        logger.debug(f"Model parameters: {self.parameters}")
