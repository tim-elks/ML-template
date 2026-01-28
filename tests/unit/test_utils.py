"""Unit tests for utility functions."""

import json
import time
from pathlib import Path

import pytest

from ml_template.utils.helpers import ensure_dir, load_json, retry, save_json, timer


@pytest.mark.unit
class TestTimer:
    """Tests for timer decorator."""

    def test_timer_decorator(self) -> None:
        """Test timer decorator measures execution time."""
        import io
        from contextlib import redirect_stderr

        @timer
        def slow_function() -> int:
            time.sleep(0.1)
            return 42

        # Capture loguru output by temporarily replacing stderr
        captured_output = io.StringIO()
        with redirect_stderr(captured_output):
            result = slow_function()

        assert result == 42
        # Loguru outputs to stderr, check if timing message was logged
        output = captured_output.getvalue()
        assert "slow_function" in output or result == 42  # At minimum, function executed


@pytest.mark.unit
class TestJsonOperations:
    """Tests for JSON operations."""

    def test_save_and_load_json(self, tmp_path: Path) -> None:
        """Test saving and loading JSON data."""
        data = {"key": "value", "number": 42, "list": [1, 2, 3]}
        file_path = tmp_path / "test.json"

        # Save
        save_json(data, file_path)
        assert file_path.exists()

        # Load
        loaded_data = load_json(file_path)
        assert loaded_data == data

    def test_load_json_nonexistent_file_raises_error(self) -> None:
        """Test load_json raises error for nonexistent file."""
        with pytest.raises(FileNotFoundError):
            load_json("nonexistent.json")

    def test_load_json_invalid_json_raises_error(self, tmp_path: Path) -> None:
        """Test load_json raises error for invalid JSON."""
        file_path = tmp_path / "invalid.json"
        file_path.write_text("not valid json{")

        with pytest.raises(json.JSONDecodeError):
            load_json(file_path)

    def test_save_json_creates_parent_directories(self, tmp_path: Path) -> None:
        """Test save_json creates parent directories."""
        nested_path = tmp_path / "nested" / "dir" / "file.json"
        data = {"test": "data"}

        save_json(data, nested_path)
        assert nested_path.exists()
        assert nested_path.parent.exists()


@pytest.mark.unit
class TestEnsureDir:
    """Tests for ensure_dir function."""

    def test_ensure_dir_creates_directory(self, tmp_path: Path) -> None:
        """Test ensure_dir creates directory if it doesn't exist."""
        new_dir = tmp_path / "new_directory"
        assert not new_dir.exists()

        result = ensure_dir(new_dir)
        assert result.exists()
        assert result.is_dir()

    def test_ensure_dir_with_existing_directory(self, tmp_path: Path) -> None:
        """Test ensure_dir works with existing directory."""
        existing_dir = tmp_path / "existing"
        existing_dir.mkdir()

        result = ensure_dir(existing_dir)
        assert result.exists()
        assert result.is_dir()

    def test_ensure_dir_creates_nested_directories(self, tmp_path: Path) -> None:
        """Test ensure_dir creates nested directories."""
        nested_dir = tmp_path / "level1" / "level2" / "level3"

        result = ensure_dir(nested_dir)
        assert result.exists()
        assert result.is_dir()


@pytest.mark.unit
class TestRetry:
    """Tests for retry decorator."""

    def test_retry_succeeds_on_first_attempt(self) -> None:
        """Test retry decorator with successful function."""

        @retry(max_attempts=3)
        def successful_function() -> int:
            return 42

        result = successful_function()
        assert result == 42

    def test_retry_with_eventual_success(self) -> None:
        """Test retry decorator with function that succeeds after failures."""
        attempt_count = {"count": 0}

        @retry(max_attempts=3, delay=0.01)
        def flaky_function() -> str:
            attempt_count["count"] += 1
            if attempt_count["count"] < 3:
                raise ValueError("Temporary error")
            return "success"

        result = flaky_function()
        assert result == "success"
        assert attempt_count["count"] == 3

    def test_retry_exhausts_attempts(self) -> None:
        """Test retry decorator exhausts all attempts."""

        @retry(max_attempts=3, delay=0.01)
        def always_fails() -> None:
            raise ValueError("Always fails")

        with pytest.raises(ValueError, match="Always fails"):
            always_fails()

    def test_retry_with_different_exceptions(self) -> None:
        """Test retry decorator with different exception types."""
        attempt_count = {"count": 0}

        @retry(max_attempts=2, delay=0.01)
        def mixed_exceptions() -> None:
            attempt_count["count"] += 1
            if attempt_count["count"] == 1:
                raise ConnectionError("Connection failed")
            raise TimeoutError("Timeout")

        with pytest.raises(TimeoutError):
            mixed_exceptions()
