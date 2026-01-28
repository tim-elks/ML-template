"""Unit tests for core models."""

import numpy as np
import pytest

from ml_template.core.models import BaseModel, ExampleModel


@pytest.mark.unit
class TestBaseModel:
    """Tests for BaseModel class."""

    def test_initialization(self) -> None:
        """Test BaseModel initialization."""
        model = BaseModel(name="test_model")
        assert model.name == "test_model"
        assert model.is_fitted is False

    def test_fit_with_valid_data(self) -> None:
        """Test fit method with valid data."""
        model = BaseModel()
        X = np.array([[1, 2], [3, 4], [5, 6]])
        y = np.array([0, 1, 0])

        result = model.fit(X, y)
        assert model.is_fitted is True
        assert result is model  # Check method chaining

    def test_fit_with_empty_data_raises_error(self) -> None:
        """Test fit raises error with empty data."""
        model = BaseModel()
        X = np.array([])

        with pytest.raises(ValueError, match="Training data cannot be empty"):
            model.fit(X)

    def test_predict_before_fit_raises_error(self) -> None:
        """Test predict raises error when model not fitted."""
        model = BaseModel()
        X = np.array([[1, 2]])

        with pytest.raises(RuntimeError, match="Model must be fitted"):
            model.predict(X)

    def test_predict_with_empty_data_raises_error(self) -> None:
        """Test predict raises error with empty data."""
        model = BaseModel()
        model.is_fitted = True  # Manually set fitted state
        X = np.array([])

        with pytest.raises(ValueError, match="Input data cannot be empty"):
            model.predict(X)

    def test_predict_after_fit(self) -> None:
        """Test predict works after fitting."""
        model = BaseModel()
        X_train = np.array([[1, 2], [3, 4]])
        y_train = np.array([0, 1])
        model.fit(X_train, y_train)

        X_test = np.array([[5, 6], [7, 8]])
        predictions = model.predict(X_test)

        assert len(predictions) == len(X_test)
        assert isinstance(predictions, np.ndarray)


@pytest.mark.unit
class TestExampleModel:
    """Tests for ExampleModel class."""

    def test_initialization_with_defaults(self) -> None:
        """Test ExampleModel initialization with defaults."""
        model = ExampleModel()
        assert model.name == "example_model"
        assert model.parameters == {}

    def test_initialization_with_parameters(self) -> None:
        """Test ExampleModel initialization with custom parameters."""
        params = {"param1": 10, "param2": "value"}
        model = ExampleModel(name="custom", **params)

        assert model.name == "custom"
        assert model.parameters == params

    def test_inheritance(self) -> None:
        """Test ExampleModel inherits from BaseModel."""
        model = ExampleModel()
        assert isinstance(model, BaseModel)
        assert hasattr(model, "fit")
        assert hasattr(model, "predict")


@pytest.mark.unit
class TestModelWorkflow:
    """Integration tests for model workflow."""

    def test_complete_workflow(self) -> None:
        """Test complete train-predict workflow."""
        # Create model
        model = ExampleModel(name="workflow_test")

        # Generate data
        X_train = np.random.rand(50, 5)
        y_train = np.random.randint(0, 2, 50)
        X_test = np.random.rand(10, 5)

        # Train
        model.fit(X_train, y_train)
        assert model.is_fitted

        # Predict
        predictions = model.predict(X_test)
        assert len(predictions) == len(X_test)
